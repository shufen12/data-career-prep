import pandas as pd
import numpy as np

raw_data = {
    'frame_id': ['F01', 'F02', 'F02', 'F03', 'F04', 'F05'],
    'sensor':   ['cam', 'cam', 'cam', 'lidar', 'cam', 'lidar'],
    'speed':    ['45.5', 'err', '50.0', None, '60.2', '58.0'],
    'weather':  ['晴天', '晴天', '晴天', None, '雨天', '雨天']
}
df = pd.DataFrame(raw_data)
df = df.drop_duplicates(subset=['frame_id'], keep='last')
df = df.reset_index(drop=True)
df['speed'] = pd.to_numeric(df['speed'], errors='coerce')
df['speed'] = df['speed'].fillna(round(df['speed'].mean(),1))
print(df['speed'])
df['weather'] = df['weather'].ffill()
print(df['weather'])
print(df)
print(df.pivot_table(index='weather', columns='sensor', values='speed',aggfunc='mean'))

# print(df.dtypes)

df.to_csv('out/day11_clean_frames.csv',index=False,encoding='utf-8-sig',)