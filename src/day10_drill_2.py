import pandas as pd
df = pd.read_csv("data/fleet_fault_log.txt",header=0,names=['vin', 'city', 'model', 'fault_level', 'daily_km', 'note'],sep=';')
# print(df.shape)
# print(df.head(2))
df = df.drop(columns=['note'])
df = df[~df['daily_km'].isna()]
df = df.drop_duplicates()
# print(df)
print(df.shape)
print(df['daily_km'].isna().sum())
alert_df = df[(df['city'].isin(["上海","深圳"])) & (df['fault_level'] >=3)]
alert_df = alert_df.sort_values(by=['fault_level','daily_km'],ascending=[False,False])
alert_df = alert_df.reset_index(drop=True)
print(alert_df)
print(alert_df.nlargest(2,'fault_level')[['vin','model','fault_level','city']])
print(df['city'].nunique())
print(df['daily_km'].describe())