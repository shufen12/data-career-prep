import pandas as pd
def analyze_takeover(file_path):
    try: 
        df = pd.read_csv(file_path,header=0,sep=',')
        # print(df.head())
        df['event_time'] = pd.to_datetime(df['event_time'], errors='coerce')  # 将event_time列转换为datetime类型
        df['hour'] = df['event_time'].dt.hour  # 提取小时信息
        df['time_period'] = pd.cut(df['hour'], bins=[0, 10, 15, 20, 24], labels=['早高峰', '午间', '晚高峰', '夜间'])
        df['speed_level'] = pd.cut(df['speed_kmh'], bins=[0, 40, 80, 150], labels=['低速', '中速', '高速'])
        print((df['speed_kmh'] > 0).all())  # 检查speed_kmh列是否全部大于0
        print((df['min_ttc'] < 0.6).any())  # 检查min_ttc列是否有一帧小于0.6
        summary = df.groupby(['weather','speed_level'], as_index=False).agg(
            样本数=('event_id', 'count'),
            接管次数=('is_takeover','sum'),
            平均TTC=('min_ttc','mean')
        )
        summary['平均TTC'] = summary['平均TTC'].round(2)  # 保留两位小数
        summary = summary.sort_values(by='接管次数', ascending=False).reset_index(drop=True)  # 按接管次数降序排序并重置索引
        print(summary)
        print(summary[summary['weather'].isin(['夜间', '雨天'])])

        assert summary['样本数'].sum() == len(df)  # 检查样本数总和是否等于原始数据长度
        assert len(df) ==60
        assert summary.isna().sum().sum() == 0  # 检查summary中是否有空值

        return summary
    except FileNotFoundError:
            print(f"文件 '{file_path}' 不存在。")
            return None

"""
现状总账:60 帧路测里一共发生了 18 次接管（总体接管率 30%），且存在 min_ttc < 0.6s 的极高危帧，系统整体风险较高。
最突出问题切片：对比各组合，夜间高速，晴天低速，雨天低速组合最危险，接管次数最多；反观 雾天不管什么速度表现都最稳，接管次数为 0。
下一步行动：优先把研发排查资源投向 雨天低速跟车、夜间高速远距识别、雨天高速远距识别。
"""

if __name__ == '__main__':
    analyze_takeover('data/day12_takeover_log.csv')