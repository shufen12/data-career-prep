"""
1.先按照车号把重复值删除，保留最新的值
2.先转换一下数据类型，把那些能转化的转换成数值类型
3.然后去除异常值，小于零或者大于一个很奇怪的数的值
4.检查缺失值，能填充的就填充，不能填充的就删除
5.最后重排序，并导出。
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
# 保存
df.to_csv("out/car_clean.csv",index=False,encoding='utf-8-sig')

summary1 = df.groupby('brand',as_index=False).agg(
    样本数=('car_name', 'count')
)
brand_top5 = summary1.sort_values(by=['样本数'],ascending=False).head(5) #   去前五的品牌
print(brand_top5)

summary2 = df.groupby('transmission_type',as_index=False).agg(
    价格中位数=('selling_price', 'median'),
    价格平均数=('selling_price','mean')
)
print(summary2)

df['车龄大小'] = pd.cut(df['vehicle_age'],bins=[0,3,6,10,float('inf'),],labels=['0-3年', '4-6年', '7-10年', '10年以上'],include_lowest=True)
print(df['车龄大小'].isna().sum()) 
summary3 = df.groupby('车龄大小',as_index=False,observed=False).agg(
    车源数=('car_name', 'count'),
    价格中位数=('selling_price', 'median'),
    行驶公里平均数=('km_driven','mean')
)
print(summary3)

#自动挡的售价均值比手动挡高一百万左右，价格中位数高五十五万左右，中位数和平均值差别很大的原因可能是有些二手车的售价很贵，抬高了平均值
#车龄为4-6年的车源数量最多，为6211，而价格中位数最高的车龄为0-3年
#这次统计的车源里面前五的品牌分别是：Maruti、Hyundai、Honda、Mashindra、Toyota