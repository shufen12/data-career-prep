import pandas as pd
df = pd.DataFrame({'speed_kmh': [42.0, 45.0, 48.0, 12.0, 15.0, 60.0],'detected': [8, 10, 9, 3, 4, 11],'total_obj': [10, 10, 12, 5, 5, 12],'weather': ['晴天', '晴天', '雨天', '雨天', '夜间', '晴天']
                
  },index=['f1', 'f2', 'f3', 'f4', 'f5', 'f6'])
print(df)
print(df.dtypes)
df = df.rename(columns={'weather':'scene'})
print(df.isna().any().any())
print(df)


print(df.loc['f2':'f4',['speed_kmh', 'scene']])
print(df.iloc[1:4, [0, 3]])
print(df.at['f5', 'speed_kmh'])
print(df.iat[5, 0])


df['recall_rate'] = (df['detected'] / df['total_obj']).round(2)
print((df['recall_rate'] >=0.5).all())
b = df[df['recall_rate'] < 0.75]
print(b)


a = df['speed_kmh'].rolling(3).mean().round(2)
print(a)
print(df.T)
