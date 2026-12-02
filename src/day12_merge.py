import pandas as pd
df1 = pd.read_csv("data/day12_frames_p1.csv")
df2 = pd.read_csv("data/day12_frames_p2.csv")
df3 = pd.read_csv("data/day12_car_meta.csv")
frames_all = pd.concat([df1,df2],ignore_index=True)
merged = pd.merge(frames_all, df3, left_on='car_id',right_on='vehicle_id', how='left') # 合并
# print(merged)
merged[['brand','algo_ver']] = merged[['brand','algo_ver']].fillna('未知')  # 将缺失值填充为 '未知'
print(merged)
result = merged.groupby(['algo_ver'], as_index=False).agg(  # 分组聚合
    样本数=('frame_id', 'count'),
    最低TTC=('min_ttc','min')
)
print(result)

assert len(merged) == len(frames_all)  # 检查样本数总和是否等于原始数据长度
assert merged['frame_id'].nunique() == len(merged)  # 检查frame_id是否唯一

"""
现状总账：合计 6 帧路测，其中 1 帧(C04)未在车辆档案中登记；
突出对比:v1.8 最低 TTC 仅 0.7s(F05)，比 v2.1(最低 0.9s)更贴近碰撞边缘，两者均有 < 1.2s 高危记录；
下一步行动：补录 C04 车辆档案，并优先回放排查 v1.8 对应的 F05 高速低 TTC 帧。
"""