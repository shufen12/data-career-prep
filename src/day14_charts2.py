import pandas as pd
import matplotlib.pyplot as plt
import os
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 优先黑体，没有就用微软雅黑
plt.rcParams['axes.unicode_minus'] = False   

df = pd.read_csv('out/blackbox2_clean.csv')
assert len(df) ==304
os.makedirs('out', exist_ok=True)

fig, axes = plt.subplots(1,3,figsize=(16,5)) # 创建3个子图

#绘制直方图
axes[0].hist(df['speed_kmh'], bins=10,edgecolor='black')
axes[0].set_title('速度分布')
axes[0].set_xlabel('km/h')
axes[0].set_ylabel('样本数')
# fig.savefig('out/speed_hist.png')
# plt.close()

#绘制散点图

g1 = df[df['is_takeover'] ==0] # 未接管
g2 = df[df['is_takeover'] ==1]

axes[1].scatter(g1['speed_kmh'],g1['min_ttc'],alpha=0.5,s=20,label='未接管',c='b')
axes[1].scatter(g2['speed_kmh'],g2['min_ttc'],alpha=0.8,s=20,label='接管',c='r')
axes[1].set_title('接管与未接管关系')
axes[1].set_xlabel('km/h')
axes[1].set_ylabel('TTC')
axes[1].legend(loc='upper right', fontsize=8, ncol=2, framealpha=0.8) # 图例

#绘制箱线图

axes[2].boxplot([g1['min_ttc'],g2['min_ttc']],tick_labels=['未接管','接管'])
axes[2].set_title('TTC箱线图')
axes[2].set_xlabel('状态')
axes[2].set_ylabel('TTC')

fig.suptitle('黑盒数据统计')
plt.tight_layout()
plt.savefig('out/day14_adas_dashboard.png')
plt.close()

#按照版本分组，统计TTC数量
df1 = df[df['hw_version']=='HW2.0']
df2 = df[df['hw_version']=='HW3.0']
df3 = df[df['hw_version']=='HW4.0']
df4 = df[df['hw_version']=='未知'] 

plt.figure(figsize=(10,6))

plt.boxplot([df1['min_ttc'],df2['min_ttc'],df3['min_ttc'],df4['min_ttc']],tick_labels=['HW2.0','HW3.0','HW4.0','未知'])
plt.title('碰撞时间和硬件版本关系')
plt.ylabel('min_ttc (s)')
plt.xlabel('硬件版本')
plt.tight_layout()
plt.savefig('out/day14_hw_boxplot.png')
plt.close()

assert os.path.exists('out/day14_adas_dashboard.png'), "图表未生成"
assert os.path.exists('out/day14_hw_boxplot.png'), "图表未生成"

print(df.groupby('hw_version',as_index=False).agg(
    最小碰撞时间中位数=('min_ttc','median'),
    样本数=('trip_id','count')
    )
    )


#大部分的速度基本都处于0到60之间
#大部分接管的min_ttc都处于0到1之间，只有个别异常值，而未接管的最小碰撞时间通常都大于1
#HW2.0版本的碰撞时间中位数最小，为1.88s下一步应该尝试升级HW2.0版本
