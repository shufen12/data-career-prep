import pandas as pd
def analyze_cars(file_path):
    df_shanghai = pd.read_csv('data/day12_cars_shanghai.csv')
    df_shenzhen = pd.read_csv('data/day12_cars_shenzhen.csv')
    df_meta = pd.read_csv(file_path)
    orders = pd.concat([df_shanghai, df_shenzhen], ignore_index=True) # 合并
    print(len(orders))
    orders = orders.drop_duplicates(subset=['order_id'], keep='last') # 去重
    orders['mileage_km'] = pd.to_numeric(orders['mileage_km'], errors='coerce') # 将里程数转换为数值类型，无法转换的设置为NaN
    orders = orders.dropna(subset=['mileage_km']) # 删除里程数为NaN的行
    orders = orders[orders['mileage_km'] >= 0] # 筛选里程数大于等于0的行
    orders = orders.reset_index(drop=True) # 重新设置索引
    print(len(orders))
    print()
    # print(orders.head())
    print(len(df_meta))
    df_meta = df_meta.drop_duplicates(subset='model_code', keep='last') # 去重
    print(len(df_meta))
    merged = pd.merge(orders, df_meta, how='left', on='model_code') # 合并
    print(len(merged))
    merged[['brand_model', 'fuel_type']] = merged[['brand_model', 'fuel_type']].fillna('未知') # 填充缺失值
    merged['deal_date'] = pd.to_datetime(merged['deal_date'], errors='coerce') # 将成交日期转换为日期类型，无法转换的设置为NaT
    merged['is_weekend'] = merged['deal_date'].dt.day_of_week >= 5 # 判断成交日期是否为周末
    merged['mileage_level'] = pd.cut(merged['mileage_km'], bins=[0,30000,80000,300000],labels=['准新车','适中','高里程'],include_lowest=True) # 生成里程等级
    print(merged)
    print(merged.isna().sum().sum()) # 检查缺失值
    summary = merged.groupby(['city','fuel_type'],as_index=False).agg(
        成交数=('order_id','count'),
        平均里程=('mileage_km','mean'),
        平均成交价=('price_wan','mean')
    )
    summary['平均里程'] = summary['平均里程'].round(1)
    summary['平均成交价'] = summary['平均成交价'].round(2)
    summary = summary.sort_values(by=['平均成交价'],ascending=False).reset_index(drop=True) # 按平均成交价降序排列并重置索引
    df1 = merged.groupby(['is_weekend'],as_index=False).agg(
        成交数=('order_id','count'),
        平均成交价=('price_wan','mean')
    )
    df1['平均成交价'] = df1['平均成交价'].round(2)
    df1 = df1.sort_values(by=['平均成交价'],ascending=False).reset_index(drop=True)
    print(summary)
    print(df1)

    assert len(merged) == len(orders) # 检查合并后数据长度是否等于原始数据长度，用来判断有没有重复值
    assert summary['成交数'].sum() == len(merged) # 检查成交数的长度是否等于合并后的数据长度
    assert merged['order_id'].nunique() == len(merged) # 检查id是不是唯一的
    return summary


if __name__ == '__main__':
    summary = analyze_cars('data/day12_model_meta.csv')

"""
1.纯电车的里程数明显小于纯油车的里程数（相差五万公里左右）
2.纯电车的成交价格明显高于纯油车（相差约十万元）
3.检查并重新录入未知的的车辆（model_code=M05）
4.周末的成交价格高于工作日（相差约三万元）
"""