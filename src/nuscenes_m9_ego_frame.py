from pyquaternion import Quaternion
import pandas as pd
from nuscenes.nuscenes import NuScenes
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

#模块A
nuse = NuScenes(version='v1.0-mini',dataroot='c:/nuscenes_data',verbose=False)
df= pd.read_csv('out/nuscenes_m9_kinematics.csv',encoding='utf-8-sig')
rows = []
for sample_token in df['sample_token']:
    sample_data_token = nuse.get('sample',sample_token)['data']['LIDAR_TOP']
    sample_data = nuse.get('sample_data',sample_data_token)
    ego_pose = nuse.get('ego_pose',sample_data['ego_pose_token'])
    yaw = Quaternion(ego_pose['rotation']).yaw_pitch_roll[0]
    people_dis = []
    car_dis = []
    all_four = []
    for ann_token in nuse.get('sample',sample_token)['anns']:
        ann = nuse.get('sample_annotation',ann_token)
        dx_s = ann['translation'][0] - ego_pose['translation'][0]
        dy_s = ann['translation'][1] - ego_pose['translation'][1]
        dist = (dx_s**2 + dy_s**2)**(1/2)
        front_x = dx_s * math.cos(yaw) + dy_s * math.sin(yaw)
        side_y = dy_s * math.cos(yaw) - dx_s * math.sin(yaw)
        assert abs((front_x**2 + side_y**2)**0.5 - dist) < 1e-6  
        category_name = ann['category_name']
        if category_name.startswith('human.pedestrian') and front_x > 0 and abs(side_y) <= 2.0:
            people_dis.append([dist,front_x])
        if category_name.startswith('vehicle.') and  category_name not in ('vehicle.bicycle', 'vehicle.motorcycle'): 
            if front_x > 0 and abs(side_y) <= 2.0:
                car_dis.append([dist,front_x])
            all_four.append([dist,front_x,side_y])  
    min_all_four = min(all_four) if all_four else None
    rows.append({
        'sample_token': sample_token,
        'ego_yaw_radian': yaw,
        'min_front_ped_dist':min([x[0] for x in people_dis]) if people_dis else None,
        'min_front_ped_x':min([x[1] for x in people_dis]) if people_dis else None,
        'min_front_four_dist':min([x[0] for x in car_dis]) if car_dis else None,
        'min_front_four_x':min([x[1] for x in car_dis])if car_dis else None,
        'nearest_four_front_x':min_all_four[1] if min_all_four else None,
        'nearest_four_side_y':min_all_four[2] if min_all_four else None,
    })
df_rows = pd.DataFrame(rows)
df = pd.merge(df,df_rows,on='sample_token',how = 'left')
df.to_csv('out/nuscenes_m9_ego_frame.csv',index=False,encoding='utf-8-sig')

#模块B
df_0796 = df[(df['scene_name'] == 'scene-0796') & (df['ego_speed_mps'] >= 2.0) & (df['min_four_wheeler_dist'] < 5.0)]
print(df_0796[['frame_idx', 'ego_speed_kmh', 'min_four_wheeler_dist', 'nearest_four_front_x', 'nearest_four_side_y']].round(3).to_string(index=False))
df_0796_top3 = df_0796.sort_values('min_four_wheeler_dist',ascending=True).reset_index(drop=True).head(3)
for rank,row in enumerate(df_0796_top3['sample_token'],start=1):
    cam_token = nuse.get('sample',row)['data']['CAM_FRONT']
    nuse.render_sample_data(cam_token, out_path=f"out/m9_796_top{rank}.png")
    plt.close('all')

#模块C
print(f'行人：\n 全量距离小于五米：{len(df[df['min_ped_dist'] < 5.0])}\n 速度大于等于2.0m/s且距离小于五米：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_ped_dist'] < 5.0)])} \n 在此基础上加前向同车道 5m 内：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_ped_dist'] < 5.0)])} \n 观察参考：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_ped_x'] < 10.0)])}')
print(f'四轮车：\n 全量距离小于五米：{len(df[df['min_four_wheeler_dist'] < 5.0])}\n 速度大于等于2.0m/s且距离小于五米：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_four_wheeler_dist'] < 5.0)])} \n 在此基础上加前向同车道 5m 内：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_four_dist'] < 5.0)])} \n 观察参考：{len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_four_x'] < 10.0)])}')

assert len(df) == 404
assert (df['min_front_ped_x'].dropna() > 0).all()
assert (df['min_front_four_x'].dropna() > 0).all()
assert len(df[df['min_ped_dist'] < 5.0]) >= len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_ped_dist'] < 5.0)]) >= len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_ped_dist'] < 5.0)])
assert len(df[df['min_four_wheeler_dist'] < 5.0]) >= len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_four_wheeler_dist'] < 5.0)]) >= len(df[(df['ego_speed_mps'] >= 2.0) & (df['min_front_four_dist'] < 5.0)])
assert (df['min_front_ped_dist'].isna() | (df['min_front_ped_dist'] >= df['min_ped_dist'] - 1e-6)).all()
assert (df['min_front_four_dist'].isna() | (df['min_front_four_dist'] >= df['min_four_wheeler_dist'] - 1e-6)).all()