import pandas as pd
import matplotlib.pyplot as plt
import os
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
os.makedirs('out', exist_ok=True)

df = pd.read_csv('out/blackbox1_clean.csv')
assert  len(df) ==208

fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(14, 10))

# 绘制第一张图(条形图)
df['AEB触发率'] = df['is_aeb'] * 100
summary1 = df.groupby('car_model',as_index=False).agg(
    AEB触发率= ('AEB触发率','mean'),
)
summary1['AEB触发率'] = round(summary1['AEB触发率'],2)
summary1 = summary1.sort_values('AEB触发率',ascending=True)
summary1 = summary1.reset_index(drop=True)

bar = axes[0,0].barh(summary1['car_model'],summary1['AEB触发率'],height=0.5)
axes[0,0].bar_label(bar,fmt='%.1f%%', padding=3)
axes[0,0].set_title('各车型AEB触发率')
axes[0,0].set_xlabel('AEB触发率(%)')
axes[0,0].set_ylabel('车型')
axes[0,0].set_xlim(0, summary1['AEB触发率'].max() * 1.15)  


# 绘制第二张图(饼图)
summary2 = df.groupby('weather',as_index=False).agg(
    样本数= ('frame_id','count'),
)
axes[0,1].pie(summary2['样本数'],labels=summary2['weather'].tolist(),autopct='%.1f%%')
axes[0,1].set_title('天气分布')
axes[0,1].axis('equal')


# 绘制第三张图(散点图)
g1 = df[df['is_aeb'] ==0]
g2 = df[df['is_aeb'] ==1]

axes[1,0].scatter(g1['speed_kmh'],g1['min_ttc'],alpha=0.5,s=20,label='未触发AEB',c='b')
axes[1,0].scatter(g2['speed_kmh'],g2['min_ttc'],alpha=0.8,s=20,label='触发AEB',c='r')
axes[1,0].set_title('AEB触发与未触发关系')
axes[1,0].set_xlabel('km/h')
axes[1,0].set_ylabel('最短碰撞时间')
axes[1,0].legend(fontsize=8,ncol=2)

# 绘制第四张图(箱线图)
df1 = df[df['sensor'] == 'cam']
df2 = df[df['sensor'] == 'lidar']

axes[1,1].boxplot([df1['min_ttc'],df2['min_ttc']],tick_labels=['cam','lidar'])
axes[1,1].set_title('传感器与最短碰撞时间的关系')
axes[1,1].set_xlabel('传感器')
axes[1,1].set_ylabel('最短碰撞时间')

plt.tight_layout()
plt.savefig('out/day14_drill_board.png')
plt.close()

assert os.path.exists('out/day14_drill_board.png')

print(summary1)
print(df.groupby('sensor',as_index=False).agg(
    最短碰撞时间中位数=('min_ttc','median'),
    样本数=('frame_id','count')
))

#车型为NIO的AEB触发率最高，为12.5%
#传感器为cam(1.94s)的最短碰撞时间比lidar(2.95)要低将近1s
#晴天的占比最高，有37.5%
#下一步优先排查一下NIO的AEB触发率和cam传感系统的传感器