#车速，碰撞时间，行程号这几个脏数据
#先将两张月份表拼接在一起，然后先进行去重（按照行程号），接着将车速转化成数字类型，再去除一些异常值，然后如果有空值就按照平均值填充。
#装行程号是否唯一，碰撞时间是否有空值，车速的长度与合并后的表长度是否相等
#导出一张干净的月度合成表，还有工况表
from cmath import e

import pandas as pd
df1 = pd.read_csv('data/blackbox2_nov.csv')
df2 = pd.read_csv('data/blackbox2_oct.csv')
orders = pd.concat([df1, df2], ignore_index=True) # 合并
print(len(orders))
orders = orders.drop_duplicates(subset=['trip_id'], keep='last') #按照行程号去重
orders['car_id'] = orders['car_id'].str.strip().str.upper() # 将车辆ID去除空格并转换为大写
orders['speed_kmh'] = pd.to_numeric(orders['speed_kmh'], errors='coerce') # 将车速转换为数值类型，无法转换的设置为NaN
orders['speed_kmh'] = orders['speed_kmh'].where((orders['speed_kmh'] >= 0) & (orders['speed_kmh'] < 150)) # 筛选车速大于等于0且小于150的行
orders['speed_kmh'] = round(orders['speed_kmh'].fillna(orders['speed_kmh'].mean()), 1) # 将车速的空值按照平均值填充
orders['min_ttc'] = pd.to_numeric(orders['min_ttc'], errors='coerce')
orders['min_ttc'] = orders['min_ttc'].where((orders['min_ttc'] >= 0) & (orders['min_ttc'] < 60))
orders = orders.dropna(subset=['min_ttc']) # 删除碰撞时间为NaN的行
orders['start_time'] = pd.to_datetime(orders['start_time'],errors='coerce') # 将发车时间转换为日期时间类型
orders['start_time'] = orders['start_time'].where(orders['start_time'].dt.year >= 2019)
orders = orders.dropna(subset=['start_time']) # 删除发车时间为NaN的行
orders['hour'] = orders['start_time'].dt.hour # 提取发车时间的小时数
orders = orders.sort_values(by=['start_time'],ascending=True).reset_index(drop=True) # 按发车时间升序排列并重置索引
print(len(orders))

df3 = pd.read_csv('data/blackbox2_car_meta.csv')
df3 = df3.drop_duplicates(subset=['car_id'], keep='last') #按照车辆ID去重
merged = pd.merge(orders, df3, how='left', on='car_id') # 合并工况表
merged[['brand','hw_version']] = merged[['brand','hw_version']].fillna('未知') # 将品牌和版本的空值填充为'未知'

assert merged.isna().sum().sum() == 0 # 检查是否有空值
assert (merged['min_ttc'] >= 0).all() # 检查碰撞时间是否有空值
assert merged['trip_id'].is_unique # 检查行程号是否唯一

merged.to_csv('out/blackbox2_clean.csv', index=False,encoding='utf-8-sig')  # 导出

merged['发车时段'] = pd.cut(merged['hour'], bins=[0,6,9,16,19,24], labels=['凌晨', '早高峰', '日间', '晚高峰', '夜间'], include_lowest=True) # 将发车时间划分为五个时段
merged['车速档位'] = pd.cut(merged['speed_kmh'],bins=[0,40,80,150],labels=['低速','中速','高速'],include_lowest=True) # 将车速划分为三个档位

summary = merged.groupby(['hw_version','车速档位'],as_index=False).agg(
    接管次数=('is_takeover','sum'),
    行程数=('trip_id','count'),
    平均TTC=('min_ttc','mean')
) # 按照硬件版本和车速分组，统计接管率和平均碰撞时间
summary['接管率'] =round(summary['接管次数']/summary['行程数'],2)
summary['平均TTC'] = round(summary['平均TTC'],2)
summary = summary.sort_values(by=['平均TTC'],ascending=True).reset_index(drop=True) # 按平均TTC降序排列并重置索引
print(summary)

summary2 = merged.groupby(merged['start_time'].dt.month,as_index=False).agg(
    接管次数=('is_takeover','sum'),
    行程数=('trip_id','count'),
    平均TTC=('min_ttc','mean')
    ) # 按照硬件版本和车速分组，统计接管率和平均碰撞时间
summary2['接管率'] =round(summary2['接管次数']/summary2['行程数'],2)
summary2['平均TTC'] = round(summary2['平均TTC'],2)
summary2 = summary2.sort_values(by=['平均TTC'],ascending=True).reset_index(drop=True)
print(summary2)

#HW2.0与高位档结合的平均TTC最低，为1.57，比第二低了将近0.4
#HW4.0及以上的版本接管率都为0，说明HW4.0及以上的版本更稳定
#10月的TTC为2.55,11月为2.75，接管率分别为0.23和0.14，说明车队再往好的方向走

