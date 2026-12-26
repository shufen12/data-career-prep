import pandas as pd
from nuscenes.nuscenes import NuScenes
import math
import sqlite3
df = pd.read_csv('out/nuscenes_m9_ego_frame.csv',encoding='utf-8-sig')

nuse = NuScenes(version='v1.0-mini',dataroot='c:/nuscenes_data',verbose=False)


df['is_night'] = df['description'].str.contains('night', case=False, na=False).astype(int)
df['heavy_occluded_ratio'] = df['heavy_occluded_count'] / df['ann_count'].where(df['ann_count'] > 0)
df['front_thw_s'] = df['min_front_four_x'] / df['ego_speed_mps'].where(df['ego_speed_mps'] >= 2.0)
rows = []
for sample_token, ego_x, ego_y, ego_yaw_radin in zip(
    df['sample_token'], df['ego_x'], df['ego_y'], df['ego_yaw_radian']
):
    anns = nuse.get('sample',sample_token)['anns']
    wide_front_ped_dist = []
    for ann_token in anns:
        ann = nuse.get('sample_annotation',ann_token)
        dx_s = ann['translation'][0] - ego_x
        dy_s = ann['translation'][1] - ego_y
        front_x = dx_s * math.cos(ego_yaw_radin) + dy_s * math.sin(ego_yaw_radin)
        side_y = dy_s * math.cos(ego_yaw_radin) - dx_s * math.sin(ego_yaw_radin)
        dist = (dx_s **2 + dy_s **2) ** 0.5
        category_name = ann['category_name']
        if category_name.startswith('human.pedestrian') and front_x > 0 and abs(side_y) <= 3.5:
            wide_front_ped_dist.append(dist)
    min_wide_front_ped_dist = min(wide_front_ped_dist) if wide_front_ped_dist else None
    rows.append({'sample_token': sample_token,
                 'min_wide_front_ped_dist': min_wide_front_ped_dist})
df_rows = pd.DataFrame(rows)
df = pd.merge(df, df_rows, on='sample_token',how = 'left')
print(df.shape)
print(df['min_wide_front_ped_dist'].count())

scene = df.groupby(['scene_token','scene_name','location','description'],as_index=False).agg(
    is_night = ('is_night', 'first'),
    frame_cnt = ('sample_token', 'count'),
    valid_speed_cnt = ('ego_speed_mps', 'count'),
    total_dist_km = ('ds_m','sum'),
    avg_speed_kmh = ('ego_speed_kmh', 'mean'),
    max_speed_kmh = ('ego_speed_kmh', 'max'),
    low_speed_cnt = ('slow', 'sum'),
    heavy_occluded_count = ('heavy_occluded_count', 'sum'),
    ann_count = ('ann_count', 'sum'),
    min_front_thw_s = ('front_thw_s', 'min'),
    hard_brake_cnt = ('is_hard_brake', 'sum'),
)
scene['total_dist_km'] = scene['total_dist_km'] / 1000
scene['low_speed_ratio'] = scene['low_speed_cnt'] / scene['valid_speed_cnt']
scene['heavy_occluded_ratio'] = scene['heavy_occluded_count'] / scene['ann_count'].where(scene['ann_count'] > 0)
scene = scene.sort_values('scene_name').reset_index(drop=True)
# print(scene.shape)
# print(scene[['scene_name', 'is_night', 'total_dist_km', 'min_front_thw_s', 'heavy_occluded_ratio']])

def add_case(row, rule_type, severity, metric_name, metric_value, trigger_reason):
    cases.append({
        'sample_token': row['sample_token'],
        'scene_token': row['scene_token'],
        'scene_name': row['scene_name'],
        'frame_idx': row['frame_idx'],
        'ego_speed_kmh': row['ego_speed_kmh'],
        'is_night': row['is_night'],
        'cam_front_path': row['cam_front_path'],
        'rule_type': rule_type,
        'severity': severity,
        'metric_name': metric_name,
        'metric_value': metric_value,
        'trigger_reason': trigger_reason
    })
cases = []
for row in df.to_dict('records'):
    if pd.notna(row['ego_acc_mps2']):
        if row['ego_acc_mps2'] <= -3.0:
            add_case(row, 'hard_brake', 'high', 'ego_acc_mps2', row['ego_acc_mps2'], f'急减速 a={row['ego_acc_mps2']:.2f} m/s2 (ego_acc_mps2 <= -3.0)')
        elif -3.0 < row['ego_acc_mps2'] <= -2.0:
            add_case(row, 'hard_brake', 'medium', 'ego_acc_mps2', row['ego_acc_mps2'],  f'急减速 a={row['ego_acc_mps2']:.2f} m/s2 (-3.0 <= ego_acc_mps2 <= -2.0)')
    if pd.notna(row['ego_speed_mps']) and pd.notna(row['min_wide_front_ped_dist']):
        if row['ego_speed_mps'] >= 2.0 and row['min_wide_front_ped_dist'] < 5.0:
            add_case(row, 'near_wide_pedestrian', 'high', 'min_wide_front_ped_dist', row['min_wide_front_ped_dist'], f'与行人距离过近 min_wide_front_ped_dist={row['min_wide_front_ped_dist']:.2f} m (ego_speed_mps >= 2.0)')
        elif row['ego_speed_mps'] >= 2.0 and 5 <= row['min_wide_front_ped_dist'] < 10:
            add_case(row, 'near_wide_pedestrian', 'medium', 'min_wide_front_ped_dist', row['min_wide_front_ped_dist'], f'与行人距离过近 min_wide_front_ped_dist={row['min_wide_front_ped_dist']:.2f} m (ego_speed_mps >= 2.0)')
    if pd.notna(row['ego_speed_mps']) and row['ego_speed_mps'] >= 2.0:
        x_hit = pd.notna(row['min_front_four_x']) and row['min_front_four_x'] <= 10.0
        thw_high = pd.notna(row['front_thw_s']) and row['front_thw_s'] < 1.8
        thw_med = pd.notna(row['front_thw_s']) and 1.8 <= row['front_thw_s'] < 2.0
        if x_hit:
            add_case(row, 'close_front_follow', 'high', 'min_front_four_x', row['min_front_four_x'], f'与前方车辆距离过近 min_front_four_x={row['min_front_four_x']:.2f} m (min_front_four_x <= 10.0)')
        elif thw_high:
            add_case(row, 'close_front_follow', 'high', 'front_thw_s', row['front_thw_s'], f'与前方车辆距离过近 front_thw_s={row['front_thw_s']:.2f} s (front_thw_s < 1.8)')
        elif thw_med:
            add_case(row, 'close_front_follow', 'medium', 'front_thw_s', row['front_thw_s'], f'与前方车辆距离过近 front_thw_s={row['front_thw_s']:.2f} s (1.8 <= front_thw_s < 2.0)')
    if pd.notna(row['ann_count']) and pd.notna(row['heavy_occluded_ratio']):
        if row['ann_count'] >= 30 and row['heavy_occluded_ratio'] >= 0.5:
            add_case(row, 'heavy_occlusion_dense', 'high', 'heavy_occluded_ratio', row['heavy_occluded_ratio'], f'该帧全部障碍物目标 heavy_occluded_ratio={row['heavy_occluded_ratio']:.2f} (ann_count >= 30)')
        elif row['ann_count'] >= 30 and 0.5 >= row['heavy_occluded_ratio'] >= 0.4:
            add_case(row, 'heavy_occlusion_dense', 'medium', 'heavy_occluded_ratio', row['heavy_occluded_ratio'], f'该帧全部障碍物目标 heavy_occluded_ratio={row['heavy_occluded_ratio']:.2f} (ann_count >= 30)')

cases_df = pd.DataFrame(cases)
cases_df.insert(0, 'case_id', range(1, len(cases_df) + 1))
# print(cases_df.to_string())


assert len(scene) == 10 and len(df) == 404 and len(cases_df) > 0
assert scene['scene_token'].is_unique and df['sample_token'].is_unique and cases_df['case_id'].is_unique
assert not cases_df.duplicated(subset = ['sample_token','rule_type']).any()
assert set(df['scene_token']).issubset(set(scene['scene_token'])) and set(cases_df['sample_token']).issubset(set(df['sample_token']))
moving_cases = cases_df[cases_df['rule_type'].isin(['near_wide_pedestrian', 'close_front_follow'])]
assert (df['front_thw_s'].dropna() > 0).all() and (moving_cases.ego_speed_kmh >= 7.2 ).all()

with sqlite3.connect('out/nuscenes.db') as conn:
    scene.to_sql('scenes', conn, if_exists='replace', index=False)
    df.to_sql('frame_metrics', conn, if_exists='replace', index=False)
    cases_df.to_sql('mined_cases', conn, if_exists='replace', index=False)

print(scene.shape)
print(df.shape)
print(cases_df.shape)
print(cases_df.groupby(['rule_type', 'severity']).size())
print(cases_df['scene_name'].value_counts())