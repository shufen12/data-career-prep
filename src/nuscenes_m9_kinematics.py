import pandas as pd
from nuscenes.nuscenes import NuScenes
df = pd.read_csv('out/nuscenes_keyframes_m8_full.csv',encoding='utf-8-sig')
df = df.sort_values(['scene_name', 'frame_idx'], ascending=[True, True]).reset_index(drop=True)
df['dx_m'] = df.groupby('scene_name')['ego_x'].diff()
df['dy_m'] = df.groupby('scene_name')['ego_y'].diff()
df['ds_m'] = (df['dx_m'] ** 2 + df['dy_m'] ** 2) ** (1/2)
df['ego_speed_mps'] = df['ds_m'] / df['dt_s']
df['ego_speed_kmh'] = df['ego_speed_mps'] * 3.6
df['dv_mps'] = df.groupby('scene_name')['ego_speed_mps'].diff()
df['ego_acc_mps2'] = df['dv_mps'] / df['dt_s']
df['is_hard_brake'] = df['ego_acc_mps2'] <= -3.0
# print(df)
nuse = NuScenes(version='v1.0-mini', dataroot='c:/nuscenes_data', verbose=False)
rows = []
for token,ego_x,ego_y in zip(df['sample_token'], df['ego_x'],df['ego_y']):
    sample = nuse.get('sample',token)
    two_wheeler_count = 0
    four_wheeler_count = 0
    two_wheeler_dist = []
    four_wheeler_dist = []
    for anns_token in sample['anns']:
        ann = nuse.get('sample_annotation',anns_token)
        category_name = ann['category_name']
        if category_name in ('vehicle.bicycle', 'vehicle.motorcycle'):
            two_wheeler_count += 1
            two_wheeler_dist.append(((ego_x - ann['translation'][0])**2 + (ego_y - ann['translation'][1])**2)**(1/2))
        elif category_name.startswith('vehicle.'): 
            four_wheeler_count += 1
            four_wheeler_dist.append(((ego_x - ann['translation'][0])**2 + (ego_y - ann['translation'][1])**2)**(1/2))
    min_two_wheeler_dist = min(two_wheeler_dist) if two_wheeler_dist else None
    min_four_wheeler_dist = min(four_wheeler_dist) if four_wheeler_dist else None
    rows.append({'sample_token':token,'two_wheeler_count':two_wheeler_count,'four_wheeler_count':four_wheeler_count,'min_two_wheeler_dist':min_two_wheeler_dist,'min_four_wheeler_dist':min_four_wheeler_dist})
df_veh = pd.DataFrame(rows)
df = df.merge(df_veh,on='sample_token',how='left')
assert df['ego_acc_mps2'].isna().sum() == 20
assert len(df) == 404
assert (df['two_wheeler_count'] + df['four_wheeler_count'] ==  df['vehicle_count']).all()
assert df['ego_speed_mps'].isna().sum() == 10
assert ((df['ego_speed_kmh'].dropna() >= 0) & (df['ego_speed_kmh'].dropna() <= 144)).all()
# print(df)

df1 = df.dropna(subset=['ego_speed_kmh']).sort_values('ego_speed_kmh', ascending=False).reset_index(drop=True)
df['slow'] = df['ego_speed_mps'] < 0.5
slow_cnt = int(df['slow'].sum())
valid_speed_cnt = int(df['ego_speed_mps'].count())

print('=' * 56)
print(f'[1. 自车车速统计 (有效帧: {valid_speed_cnt} / {len(df)})]')
print('=' * 56)
print(f"  最高车速: {df1['ego_speed_kmh'].iloc[0]:6.2f} km/h ({df1['ego_speed_mps'].iloc[0]:5.2f} m/s) | {df1['scene_name'].iloc[0]} 第 {df1['frame_idx'].iloc[0]:>2d} 帧 ({df1['sample_token'].iloc[0][:8]}...)")
print(f"  中位车速: {df1['ego_speed_kmh'].median():6.2f} km/h ({df1['ego_speed_mps'].median():5.2f} m/s)")
print(f"  最低车速: {df1['ego_speed_kmh'].iloc[-1]:6.2f} km/h ({df1['ego_speed_mps'].iloc[-1]:5.2f} m/s) | {df1['scene_name'].iloc[-1]} 第 {df1['frame_idx'].iloc[-1]:>2d} 帧 ({df1['sample_token'].iloc[-1][:8]}...)")
print(f"  极低速帧 (<0.5 m/s): {slow_cnt} / {valid_speed_cnt} 帧 (占比 {slow_cnt / valid_speed_cnt:.1%})")

df2 = df.dropna(subset=['ego_acc_mps2']).sort_values('ego_acc_mps2', ascending=False).reset_index(drop=True)
brake_df = df2[df2['is_hard_brake']]

print('\n' + '=' * 56)
print(f"[2. 加速度与急减速质检 (有效帧: {len(df2)} / {len(df)})]")
print('=' * 56)
print(f"  最大加速度: {df2['ego_acc_mps2'].iloc[0]:+6.2f} m/s^2 | {df2['scene_name'].iloc[0]} 第 {df2['frame_idx'].iloc[0]:>2d} 帧 | dt={df2['dt_s'].iloc[0]:.3f}s | v={df2['ego_speed_kmh'].iloc[0]:.2f} km/h")
print(f"  最小加速度: {df2['ego_acc_mps2'].iloc[-1]:+6.2f} m/s^2 | {df2['scene_name'].iloc[-1]} 第 {df2['frame_idx'].iloc[-1]:>2d} 帧 | dt={df2['dt_s'].iloc[-1]:.3f}s | v={df2['ego_speed_kmh'].iloc[-1]:.2f} km/h")
print(f"  急减速帧数 (<= -3.0 m/s^2): {int(df2['is_hard_brake'].sum())} 帧")
if len(brake_df) > 0:
    print('\n  急减速明细:')
    print(brake_df[['scene_name', 'frame_idx', 'dt_s', 'ego_speed_kmh', 'ego_acc_mps2']].round({'dt_s': 3, 'ego_speed_kmh': 2, 'ego_acc_mps2': 2}).to_string(index=False))

df3 = df[df['ego_speed_mps'] >= 2]
print('\n' + '=' * 56)
print(f"[3. 运动中近距高危初筛 (v >= 2.0 m/s, 共 {len(df3)} 帧; 距离 < 5.0 m)]")
print('=' * 56)
print(f"  近距行人帧数  : {(df3['min_ped_dist'] < 5).sum():>3d} 帧")
print(f"  近距两轮车帧数: {(df3['min_two_wheeler_dist'] < 5).sum():>3d} 帧")
print(f"  近距四轮车帧数: {(df3['min_four_wheeler_dist'] < 5).sum():>3d} 帧")
print('=' * 56)


df.to_csv('out/nuscenes_m9_kinematics.csv',index=False, encoding='utf-8-sig')