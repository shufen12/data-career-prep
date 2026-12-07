"""
二手车市场数据清洗、多维统计与可视化脚本（data/cardekho_used_cars.csv）
1. 读入原始数据并删除多余索引列 Unnamed: 0，执行全行去重
2. 过滤异常记录（保留车龄 >= 0、公里数 <= 600000、座位数 >= 2）并剔除空值
3. 通过 4 项 assert 硬校验后导出清洗表 out/car_clean.csv
4. 输出品牌 Top 5、变速箱价格对比、车龄分箱统计，并生成高清分析图
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
pd.set_option('display.max_columns', None)  # 显示全部列，不打省略号 ...
pd.set_option('display.width', 1000)        # 放宽每行宽度，防止一行被折成好几段
plt.rcParams['font.sans-serif'] = ['SimHei'] # 解决中文乱码
plt.rcParams['axes.unicode_minus'] = False # 解决负号
pd.set_option('display.float_format', '{:.2f}'.format) # 设置小数点后两位,不使用科学计数法
os.makedirs('out', exist_ok=True)

df = pd.read_csv('data/cardekho_used_cars.csv',header=0,sep=',',encoding='utf-8')
df = df.drop(columns=['Unnamed: 0'])
print(len(df))
# df.info()
# print(df.head())
# print(df.describe())

# 去除重复值
df = df.drop_duplicates().reset_index(drop=True)
print(len(df))
print(df.describe())

# 检查异常值
df = df[df['vehicle_age'] >=0].reset_index(drop=True)
df = df[df['km_driven'] <=600000].reset_index(drop=True)
df = df[df['seats'] >=2].reset_index(drop=True)

#去除空值
df = df.dropna().reset_index(drop=True)
print(len(df))

assert df.isnull().sum().sum() == 0
assert df.duplicated().sum() == 0
assert (df['vehicle_age'] >=0).all()
assert (df['selling_price'] >0).all()

# 保存
df.to_csv("out/car_clean.csv",index=False,encoding='utf-8-sig')

summary1 = df.groupby('brand',as_index=False).agg(
    样本数=('car_name', 'count')
)
brand_top5 = summary1.sort_values(by=['样本数'],ascending=False).head(5).reset_index(drop=True) #   去前五的品牌
print(brand_top5)

summary2 = df.groupby('transmission_type',as_index=False).agg(
    价格中位数=('selling_price', 'median'),
    价格平均数=('selling_price','mean')
)
print(summary2)

df['车龄大小'] = pd.cut(df['vehicle_age'],bins=[0,3,6,10,float('inf')],labels=['0-3年', '4-6年', '7-10年', '10年以上'],include_lowest=True)
print(df['车龄大小'].isna().sum()) 
summary3 = df.groupby('车龄大小',as_index=False,observed=False).agg(
    车源数=('car_name', 'count'),
    价格中位数=('selling_price', 'median'),
    行驶公里平均数=('km_driven','mean')
)
print(summary3)

#自动挡的售价均值比手动挡高一百万左右，价格中位数高五十五万左右，中位数和平均值差别很大的原因可能是有些二手车的售价很贵，抬高了平均值
#车龄为4-6年的车源数量最多，为6211，而价格中位数最高的车龄为0-3年
#这次统计的车源里面前五的品牌分别是：Maruti、Hyundai、Honda、Mahindra、Toyota


# 可视化
#1.条形图
fig, ax = plt.subplots(figsize=(8, 5)) # 设置画布大小
brand_top5 = brand_top5.sort_values(by=['样本数'],ascending=True) # 按样本数排序
barh = ax.barh(brand_top5['brand'],brand_top5['样本数'],color='#FFA500',height=0.5)
ax.bar_label(barh,fmt='%d',color='#000000',fontsize=10,padding=3)
ax.set_title('二手车车源数量 Top 5 品牌分布',fontsize=15)
ax.set_xlabel('样本数')
ax.set_ylabel('品牌')

plt.savefig('out/cars_brand_top5.png',dpi=300)
plt.close()
assert os.path.exists('out/cars_brand_top5.png')