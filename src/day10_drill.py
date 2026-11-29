import pandas as pd
df = pd.read_csv("data/sim_eval_log.txt",header=None,names=['case_id', 'scene', 'speed', 'min_ttc', 'takeover', 'version'],sep="|")
# print(df.shape)
# print(df.head(2))
df = df.drop_duplicates()
# print(df)
df = df[~df['speed'].isna()]
# print(df)
print(df['speed'].isna().sum())
danger = df[(df['scene'].isin(["雨天路口","夜间无灯"])) & (df['takeover'] == 1) & (df['min_ttc'] < 1.0)]
danger = danger.sort_values(by=['min_ttc','speed'],ascending=[True,False])
danger = danger.reset_index(drop=True)
print(danger)
print(danger.nlargest(2,'speed')[['case_id','scene','speed','min_ttc']])
print(df['speed'].describe())