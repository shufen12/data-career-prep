"""
1.先进行数据的勘察，找出哪些地方存在异常值，空值，脏数据
2.对数据进行预处理，将脏数据进行清理，将空值进行填充，将异常值进行处理
3.按照业务要求对清洗后的数据进行处理
4.进行数据可视化
5.进行数据存储
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 优先黑体，没有就用微软雅黑
plt.rcParams['axes.unicode_minus'] = False   
os.makedirs('out', exist_ok=True)  # 自动确保输出文件夹存在，防报错

df1 = pd.read_csv('data/blackbox4_car_config.csv')
df2 = pd.read_csv('data/blackbox4_road_frames.csv')
df2 = df2.drop(columns=['Unnamed: 0'])
df2['ego_speed'] = pd.to_numeric(df2['ego_speed'], errors='coerce')
df2['timestamp'] = pd.to_datetime(df2['timestamp'], errors='coerce')
df1['car_id']=df1['car_id'].str.strip().str.upper()
df2['car_id']=df2['car_id'].str.strip().str.upper() 
df2 = df2.sort_values('timestamp', ascending=True) # 按时间排序
df1 = df1.drop_duplicates(subset=['car_id'],keep='last') # 维表去重
df2 = df2.drop_duplicates('frame_id',keep='last') # 主表去重
df = pd.merge(df2, df1, on='car_id',how='left') #合并
assert len(df) == len(df2) # 数据长度一致
# df.info()
# print(df.describe())

df=df[((df['ego_speed'] >= 0) & (df['ego_speed'] <= 160)) | (df['ego_speed'].isna())]
df = df[((df['min_ttc'] >= 0) & (df['min_ttc'] <= 20)) | (df['min_ttc'].isna())]
df['weather'] = df['weather'].str.strip().str.lower()
df['road_type'] = df['road_type'].str.strip().str.lower()
df['ego_speed'] = df['ego_speed'].fillna(df['ego_speed'].mean()) # ego_speed空值填充
df['road_type'] = df['road_type'].fillna('未知')
# df.info()
# print(df.describe())

#根据业务要求对清洗后的数据进行处理
summary1_ver = df.groupby(['hw_version'],as_index=False).agg(
    接管率=('is_takeover','mean'),
    最小碰撞时间中位数=('min_ttc','median'),
    帧数=('sensor_suite','count')
)
# print(summary1)

summary2_wea = df.groupby(['road_type','weather'],as_index=False).agg(
    接管率=('is_takeover','mean'),
    最小碰撞时间中位数=('min_ttc','median')
)
summary2_wea = summary2_wea.sort_values(by=['最小碰撞时间中位数','接管率'],ascending=[True,False]).reset_index(drop=True)
print(summary2_wea)

df['速度档位'] = pd.cut(df['ego_speed'],bins=[0,40,80,160],labels=['低速','中速','高速'],include_lowest=True)
summary3_speed = df.groupby(['速度档位'],as_index=False,observed=False).agg(
    帧数=('sensor_suite','count'),
    接管率=('is_takeover','mean'),
    最小碰撞时间中位数=('min_ttc','median')
)

df = df.sort_values(['car_id', 'timestamp'], ascending=True).reset_index(drop=True)
df['roll3_speed'] = df.groupby('car_id')['ego_speed'].rolling(3).mean().reset_index(level=0, drop=True)
print(df['roll3_speed'])

df.to_csv('out/blackbox4_clean.csv', index=False)
print(df['ego_speed'].describe())

assert os.path.exists('out/blackbox4_clean.csv') #导出成功
assert df.duplicated(subset='frame_id').sum() == 0
assert df['ego_speed'].isna().sum() ==0
assert (((df['ego_speed'] >= 0) & (df['ego_speed'] <= 160)) | (df['ego_speed'].isna())).all()
assert (((df['min_ttc'] >= 0) & (df['min_ttc'] <= 20)) | (df['min_ttc'].isna())).all()

# 数据可视化
fig, axes = plt.subplots(1,2,figsize=(15,8))
# 1 条形图
summary1_ver = summary1_ver.sort_values('接管率',ascending=True)
barh=axes[0].barh(summary1_ver['hw_version'],summary1_ver['接管率'],height=0.3,color='#FFA500')
axes[0].bar_label(barh,fmt='%.2f',color='#000000',fontsize=10,padding=3)
axes[0].set_title('不同版本车辆接管率对比',fontsize=15)
axes[0].set_xlabel('接管率')
axes[0].set_ylabel('版本')
axes[0].set_xlim(0, summary1_ver['接管率'].max() * 1.15)
#2 箱线图
g1 = df[df['weather'] =='rainy']
g2 = df[df['weather'] =='sunny']
g3 = df[df['weather'] =='foggy']

axes[1].boxplot([g1['min_ttc'].dropna(),g2['min_ttc'].dropna(),g3['min_ttc'].dropna()],tick_labels=['雨天','晴天','雾天'],widths=0.4)
axes[1].set_title('最小碰撞时间分布',fontsize=15)
axes[1].set_xlabel('天气')
axes[1].set_ylabel('min_ttc (s)')

plt.tight_layout()
plt.savefig('out/blackbox4_charts.png',dpi=300,bbox_inches='tight')
plt.close()
assert os.path.exists('out/blackbox4_charts.png')

plt.figure(figsize=(15,8))
bar=plt.bar(summary3_speed['速度档位'],summary3_speed['帧数'],color='#FFA500',width=0.3)
plt.bar_label(bar,fmt='%d',color='#000000',fontsize=10,padding=3)
plt.title('不同速度档位车辆帧数对比',fontsize=15)
plt.xlabel('速度档位')
plt.ylabel('帧数')
plt.ylim(0, summary3_speed['帧数'].max() * 1.15)
plt.tight_layout()                      # 自动挤一挤四周边距，防止中文标题/刻度被裁掉一半
plt.savefig('out/blackbox4_bar_chart.png', dpi=300, bbox_inches='tight')   # 保存高清图片（dpi=150~300，越高越清晰；必须写在 show 之前！）
plt.close()  
assert os.path.exists('out/blackbox4_bar_chart.png')

#速度为中速（40-80km/h）的帧数最多，有245帧
#HW3.0的接管率最高，为0.12
#晴天的最小碰撞时间中位数最大，雾天的最低。下一步可以优化雾天时的传感器性能
#当路的类型为ramp，天气为foggy时，最小碰撞时间中位数最低(2.015)，接管率最高(0.286)。下一步可以优化路网