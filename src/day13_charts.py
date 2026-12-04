import matplotlib.pyplot as plt
import pandas as pd
import os
plt.rcParams['font.sans-serif'] = ['SimHei'] # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False # 解决负号'-'显示为方块的问题
df_clean = pd.read_csv('out/blackbox2_clean.csv') # 读取数据
assert len(df_clean) == 304 # 检查数据行数

#处理折线图
df_clean = df_clean.sort_values('hour',ascending=True)
# print(df_clean.head())
summary1 = df_clean.groupby('hour',as_index=False).agg(
接管次数= ('is_takeover','sum'),
样本数= ('trip_id','count')
)
summary1['接管率'] = (summary1['接管次数']/(summary1['样本数'])*100).round(2)
plt.figure(figsize=(10,6)) # 设置图表大小
plt.title('不同时段接管率(%)')
plt.xlabel('时段')
plt.ylabel('接管率(%)')
x = summary1['hour'] # x轴数据
y = summary1['接管率'] # y轴数据
plt.plot(x,y,marker='o', label='接管率', color='r',linewidth=2) # 绘制折线图
plt.ylim(0, y.max() + 6 ) # 设置y轴范围
for xi, yi in zip(x, y):
    plt.text(xi, yi + 0.8, f'{yi:.1f}%', ha='center', va='bottom', fontsize=9,
             bbox=dict(facecolor='white', edgecolor='none', alpha=0.85, pad=1)
            )
plt.xticks(x)
plt.grid(True, linestyle='--', alpha=0.5) # 添加网格线
plt.legend() # 显示图例
plt.tight_layout()  # 调整子图参数，使之填充整个绘图区域
plt.savefig('out/day13_hour_trend.png',dpi=150)
# plt.show()
plt.close()

#处理条形图
summary2 = df_clean.groupby('brand',as_index=False).agg(
接管次数= ('is_takeover','sum'),
样本数= ('trip_id','count')
)
summary2['接管率'] = (summary2['接管次数']/(summary2['样本数'])*100).round(2)
summary2 = summary2.sort_values(by=['接管率'],ascending=True).reset_index(drop=True)

plt.figure(figsize=(10,6))
plt.title('品牌接管率(%)')
plt.xlabel('接管率(%)')
plt.ylabel('汽车品牌')
bars = plt.barh(summary2['brand'],summary2['接管率'],color='r',height=0.5) # 绘制条形图
plt.bar_label(bars, fmt='%.1f%%', padding=3)  # 添加标签
# plt.yticks(y)
plt.grid(axis='x', linestyle='--', alpha=0.5) # 添加网格线
plt.tight_layout() # 调整子图参数，使之填充整个绘图区域
plt.savefig('out/day13_brand_rate.png',dpi=150)
plt.close()


#处理饼图
summary3 = df_clean.groupby('hw_version',as_index=False).agg(
样本数= ('trip_id','count')
)
plt.figure(figsize=(7, 7)) # 设置图表大小
plt.pie(summary3['样本数'], labels=summary3['hw_version'].tolist(), autopct='%.1f%%', shadow=True)
plt.title('不同版本占比')
plt.axis('equal') # 设置正圆
plt.savefig('out/day13_hw_pie.png',dpi=150)
plt.close()

for path in ['out/day13_hour_trend.png', 'out/day13_brand_rate.png', 'out/day13_hw_pie.png']:
    assert os.path.exists(path), f"图表文件未生成：{path}"



#比亚迪品牌的接管率最高，足足有49.1%，而华为问界的接管率只有0%
#第九个小时的接管率最高，有28.6%，第21个小时的接管率最低，有10%
#HW2.0版本占比最高，有31.9%，HW4.0最低，有12.8%