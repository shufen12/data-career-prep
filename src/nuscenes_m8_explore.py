from nuscenes.nuscenes import NuScenes
import pandas as pd
import os
nuse = NuScenes(version='v1.0-mini',dataroot='c:/nuscenes_data',verbose=False)
row = []
for scene in nuse.scene:
    log = nuse.get('log',scene['log_token'])
    print(scene['name'],scene['nbr_samples'],log['location'],log['date_captured'],scene['description'])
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
        pedestrian_count = 0
        heavy_occluded_count = 0
        for ann_token in sample['anns']:
            ann = nuse.get('sample_annotation',ann_token)
            category_name = ann['category_name']
            visibility_token = ann['visibility_token']
            if category_name.startswith('human.pedestrian'):
                pedestrian_count += 1
            if visibility_token == '1':
                 heavy_occluded_count +=1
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
            'heavy_occluded_count':heavy_occluded_count
        })
        cur_token = sample['next']
        frame_idx += 1
    assert frame_idx == scene['nbr_samples']
df = pd.DataFrame(row)
print(df)
# print(df.head())
# print(df.shape)
os.makedirs('out', exist_ok=True)  
assert len(df) == len(nuse.sample)
assert df[['scene_name', 'sample_token', 'ego_x', 'ego_y', 'cam_front_path']].isna().sum().sum() == 0
df.to_csv('out/nuscenes_keyframes_m8.csv', index=False, encoding='utf-8-sig')
summary1 = df.groupby(df['location']).agg(
    场景数量 = ('scene_name', 'nunique'),
    总帧数 = ('timestamp_s', 'count')
)
print(summary1)
max_scene = df.sort_values('ann_count', ascending=False).iloc[0]['scene_name']
print(f"最大值：{df['ann_count'].max()}, 对应的scene——name:{max_scene}, 全量均值：{df['ann_count'].mean():.1f},")
print(f"总重度遮挡数占总障碍物框数百分比：{df['heavy_occluded_count'].sum() / df['ann_count'].sum():.1%}") 


#1.本次一共统计了十个场景，共404帧，波士顿 4 场景 163 帧、新加坡 3 个街区共 6 场景 241 帧；单帧障碍物均值 45.9、峰值 scene-0061 156 框；按照总重度遮挡数占总障碍物数的百分比算出全局重度遮挡占比 29.6%（2Hz 关键帧、重度遮挡指可见度 0–40%（visibility_token=='1'））
#2.场景scene-0061障碍物最多可能是因为，其场景里面停着卡车，旁边又有施工，又在路口左转，后面还有跟车。情况太复杂，导致障碍物密度相较于其他场景飙升。最后三段都带着夜晚的高难度标签，占了全部场景的3成。
#3.建议优先盯车况复杂的场景。比如夜晚，施工，路口转弯，后方，前方有车辆的场景。质检时记得核对最后拿到的总帧数与源数据库的帧数相不相等。其次检查坐标，场景，传感器这些字符串类型的数据有没有空值。