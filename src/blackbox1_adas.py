"""
1. 定问题（先想清楚要什么，不动代码）
      ↓
2. 先验尸（只看不改：大小、类型、重复、空值、极值）
      ↓
3. 按序洗（①去重 → ②转类型 → ③挡物理异常 → ④删必删空行 → ⑤填可救空值）
      ↓
4. 装安检（assert 硬校验 → 导出干净底表 df_clean）
      ↓
5. 做分析（整体分布 / 高危筛选 / 时序连续检测 / 分组对比）
      ↓
6. 写结论（3 句带数字的人话 + 图表交付）
"""
import pandas as pd
def run_blackbox1_adas_pipeline(file_path):
    try:

        df = pd.read_csv(file_path,header=0,sep=',')

        print(len(df)) #原始数据

        df = df.drop_duplicates(subset='frame_id',keep='last') #删除重复行

        print(len(df)) #去重后的数据

        # print(len(df), df['frame_id'].nunique())
        df = df.reset_index(drop=True) #重新排序索引
        df['speed_kmh'] = pd.to_numeric(df['speed_kmh'],errors='coerce') #尝试将speed_kmh列转换为数字
        df = df[df['speed_kmh'].isna() | ((df['speed_kmh'] >= 0) & (df['speed_kmh'] <= 120))] #筛选出speed_kmh列的值在0到120之间的行
        df['min_ttc'] = pd.to_numeric(df['min_ttc'],errors='coerce') #尝试将min_ttc列转换为数字
        df = df[df['min_ttc'].isna() | ((df['min_ttc'] >= 0) & (df['min_ttc'] <= 10))] #筛选出min_ttc列的值在0到10之间的行
        # print(df['min_ttc'].describe())
        df = df.dropna(subset=['min_ttc']) #删除空值
        df['speed_kmh'] = df['speed_kmh'].fillna(round(df['speed_kmh'].mean(),2)) #DF.fillna()填充空值
        df['weather'] = df['weather'].ffill() #填充空值
        df= df.dropna() #删除空值行
  
        df_clean = df.reset_index(drop=True) #重新排序索引

        print(len(df_clean)) #清理完毕的数据

        assert df_clean['frame_id'].is_unique #检查frame_id列是否唯一
        assert df_clean.isna().sum().sum() == 0 #检查数据是否为空
        assert(df_clean[['min_ttc','speed_kmh']] >= 0).all().all() #检查数据列是否小于0
        df_clean.to_csv("out/blackbox1_clean.csv",index=False,encoding='utf-8-sig') #保存清洗好的数据

        high_rask_df = df_clean[(df_clean['min_ttc'] < 1.5) & (df_clean['mode'] == 'NOA')] #筛选出min_ttc小于1.5且mode为NOA的行,重制成高危表
        high_rask_df = high_rask_df.sort_values(by='min_ttc',ascending=True) #按min_ttc列升序排序
        high_rask_df = high_rask_df.reset_index(drop=True) #重新排序索引

        print(len(high_rask_df)) #高危帧数数据

        print(high_rask_df.head()) #输出前5行数据
        high_rask_df.to_csv("out/blackbox1_high_risk.csv",index=False,encoding='utf-8-sig') #保存高危数据

        df_judgment = df_clean.sort_values(by='frame_id',ascending=True) #按frame_id列升序排序
        if (df_judgment['is_aeb'].rolling(2).sum() == 2).any(): #判断is_aeb列是否连续两个1
            num_dg = df_judgment.loc[df_judgment['is_aeb'].rolling(2).sum() == 2, ['frame_id','sensor','weather']] #获取连续两个1的帧编号
            num_dg = num_dg.sort_values(by='frame_id') #按frame_id列升序排序
            num_dg = num_dg.reset_index(drop=True) #重置索引
            print(f"警告帧编号：{num_dg}")
        print(round(df_clean.pivot_table(values='speed_kmh',index='weather',columns='sensor',aggfunc='mean'),1)) #打印用透视汇总表对比不同天气 × 传感器下的平均车速（保留 1 位小数）
        print(df_clean['speed_kmh'].describe()) #打印speed_kmh列的统计信息


    except FileNotFoundError:
            print(f"文件 '{file_path}' 不存在。")
            return None

    return df_clean

if __name__ == '__main__':
    run_blackbox1_adas_pipeline('data/blackbox1_adas_log.csv')
    
"""
1.我发现车速的波动比较大，标准差大概占了1/3
2.雨天和cam还有夜晚和cam组合问题最突出
3.下一步优先排查雨天和cam
4.雨天cam车速比lidar车速低14左右，夜晚cam车速比lidar车速低10左右

"""