from nuscenes.nuscenes import NuScenes
import pandas as pd
import os
import matplotlib
matplotlib.use("Agg")
nuse = NuScenes(version='v1.0-mini',dataroot='c:/nuscenes_data',verbose=False)
row = []
veh_types = set()
for scene in nuse.scene:
    log = nuse.get('log',scene['log_token'])
    # print(scene['name'],scene['nbr_samples'],log['location'],log['date_captured'],scene['description'])
    cur_token = scene['first_sample_token']
    frame_idx = 0
    while cur_token != '':
        sample = nuse.get('sample',cur_token)
        sample_data_leida = nuse.get('sample_data',sample['data']['LIDAR_TOP'])
        ego_pose = nuse.get('ego_pose',sample_data_leida['ego_pose_token'])
        transform0 = ego_pose['translation'][0]
        transform1 = ego_pose['translation'][1]
        timestamp = sample_data_leida['timestamp'] / 1e6
        sample_data_cam = nuse.get('sample_data',sample['data']['CAM_FRONT'])
        filename = sample_data_cam['filename']
        ped_dists = []
        veh_dists = []
        pedestrian_count = 0
        heavy_occluded_count = 0
        vehicle_count = 0
        for ann_token in sample['anns']:
            ann = nuse.get('sample_annotation',ann_token)
            category_name = ann['category_name']
            visibility_token = ann['visibility_token']
            if category_name.startswith('vehicle.'):
                vehicle_count += 1
                veh_types.add(category_name)
                veh_dists.append(((ego_pose['translation'][0] - ann['translation'][0]) ** 2 + (ego_pose['translation'][1] - ann['translation'][1]) ** 2 ) ** (1/2))
            if category_name.startswith('human.pedestrian'):
                pedestrian_count += 1
                ped_dists.append(((ego_pose['translation'][0] - ann['translation'][0]) ** 2 + (ego_pose['translation'][1] - ann['translation'][1]) ** 2 ) ** (1/2))
            if visibility_token == '1':
                 heavy_occluded_count +=1
        min_ped_dist = min(ped_dists) if ped_dists else None
        min_veh_dist = min(veh_dists) if veh_dists else None
        row.append({
            'scene_token': scene['token'],
            'scene_name': scene['name'],
            'location': log['location'],
            'description':scene['description'],
            'sample_token':sample['token'],
            'frame_idx':frame_idx,
            'timestamp_s':timestamp,
            'ego_x':transform0,
            'ego_y':transform1,
            'cam_front_path':filename,
            'ann_count':len(sample['anns']),
            'pedestrian_count':pedestrian_count,
            'heavy_occluded_count':heavy_occluded_count,
            'vehicle_count':vehicle_count,
            'min_ped_dist':min_ped_dist,
            'min_veh_dist':min_veh_dist
        })
        cur_token = sample['next']
        frame_idx += 1
    assert frame_idx == scene['nbr_samples']
df = pd.DataFrame(row)
df = df.sort_values(['scene_name', 'frame_idx'],ascending=[True,True])
df['dt_s'] = df.groupby('scene_name')['timestamp_s'].diff()
print(df)

os.makedirs('out', exist_ok=True)  
assert len(df) == len(nuse.sample)
assert df[['scene_name', 'sample_token', 'ego_x', 'ego_y', 'cam_front_path']].isna().sum().sum() == 0
assert df['ann_count'].sum() == len(nuse.sample_annotation)
assert df['dt_s'].isna().sum() == 10
assert (df['dt_s'].dropna() > 0).all()

df.to_csv('out/nuscenes_keyframes_m8_full.csv', index=False, encoding='utf-8-sig')

print(f'时间差最大值：{df['dt_s'].max()}，时间差最小值：{df['dt_s'].min()}，时间差中位数：{df['dt_s'].median()}')
ped_min_row = df.sort_values('min_ped_dist',ascending=True).iloc[0]
print(f'与人的最小距离：{ped_min_row['min_ped_dist']}，对应场景：{ped_min_row['scene_name']}，对应帧：{ped_min_row['frame_idx']}')
veh_min_row = df.sort_values('min_veh_dist',ascending=True).iloc[0]
print(f'与车的最小距离：{veh_min_row['min_veh_dist']}，对应场景：{veh_min_row['scene_name']}，对应帧：{veh_min_row['frame_idx']}')
print(sorted(veh_types))
df_bad = df[(df['dt_s'] < 0.4) | (df['dt_s'] > 0.6)]
print(f"时间差小于0.4或大于0.6的场景数：{len(df_bad)}")
if len(df_bad) > 0:
    print(df_bad)
print(f'与人距离小于五米的帧数：{len(df[df['min_ped_dist'] < 5.0])},与车的距离小于五米的帧数：{len(df[df['min_veh_dist'] < 5.0])}')
max_ann_count = df.sort_values('ann_count', ascending=False).iloc[0]
sample_token = max_ann_count['sample_token']
peak_cam = nuse.get('sample', sample_token)
peak_cam_token = peak_cam['data']['CAM_FRONT']
nuse.render_sample_data(peak_cam_token, out_path="out/scene0061_peak_frame.png")
# summary1 = df.groupby(df['location']).agg(
#     场景数量 = ('scene_name', 'nunique'),
#     总帧数 = ('timestamp_s', 'count')
# )
# print(summary1)
# max_scene = df.sort_values('ann_count', ascending=False).iloc[0]['scene_name']
# print(f"最大值：{df['ann_count'].max()}, 对应的scene——name:{max_scene}, 全量均值：{df['ann_count'].mean():.1f},")
# print(f"总重度遮挡数占总障碍物框数百分比：{df['heavy_occluded_count'].sum() / df['ann_count'].sum():.1%}") 

# 1.2hz时间差dt_s的最大值为0.6秒，最小值为0.4秒，中位数为0.5秒，时间差大于0.6或者小于0.4的帧数有六帧。剔除10帧空值，共检验有394帧间隔。与人的距离小于五米的帧数有14帧（最小距离为2.42米，对应场景为scene-0061，对应帧号为4），与车的距离小于五米的帧数有88帧（最小距离为3.03米，对应场景为scene-0757，对应帧号为25）。该距离使用平面二维坐标x，y之间的距离来计算。没有目标就保留空值。vehicle.*包含了['vehicle.bicycle', 'vehicle.bus.bendy', 'vehicle.bus.rigid', 'vehicle.car', 'vehicle.construction', 'vehicle.motorcycle', 'vehicle.trailer', 'vehicle.truck']八类。
# 2.在工程上，一般把dt_s > 0.75s 或0.8s才判定为真正丢帧。而把dt_s < 0判为时间倒流脏数据。而会出现间隔为0.6和间隔0.4秒的帧数原因是因为激光雷达的扫描频率是20hz（0.05秒），而系统会隔大约10圈选一圈来作为关键帧，有时候中间只隔了八圈（0.4秒），有时候隔了12圈（0.6秒）。只要相隔不超过15或者16圈在工程上都不算失帧。在scene-0061中我看到了车辆行驶在施工现场，周围有护栏已经施工放的路障一类，前方还有车辆。路况比较复杂，所以障碍物数量多。
# 3.拆口径：刚刚打印出来的八类车里面混入了两轮车，而两轮车的危险性与四轮车完全不一样。况且我们算的距离是二者中心点之间的距离，若加上车本身的宽度，二者实际相隔距离可能不足两米。在现实情况中属于比较危险了。所以后续需要将两轮车与四轮车分开来统计。并注明中心的距离口径。
# 立规矩：在明天算车速的时候既然知道了每一帧之间的时间间隔，就不能拿固定的0.5秒来计算车速。否则算出来的车速会有很大的偏差。并将相距小于5米的14个近距离行人帧和88个近距离车辆帧列为出筛选池。后续叠加上自车速度，再做精准筛查和原图复核。