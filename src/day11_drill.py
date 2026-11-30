import pandas as pd

fleet_raw = {
    'car_id':  ['C101', 'C102', 'C101', 'C103', 'C104', 'C105'],
    'mode':    ['NOA', 'LCC', 'NOA', 'NOA', 'LCC', 'NOA'],
    'soc_pct': ['82', 'bad', '80', None, '15', '18'],
    'city':    ['上海', '深圳', '上海', None, '上海', '深圳']
}
df = pd.DataFrame(fleet_raw)
df = df.drop_duplicates(subset=['car_id'], keep='last')
df = df.reset_index(drop=True)
df['soc_pct'] = pd.to_numeric(df['soc_pct'], errors='coerce')
df['soc_pct'] = df['soc_pct'].fillna(round(df['soc_pct'].mean(),1))
df['city'] = df['city'].ffill()
print(df)

clear_df = df[(df['soc_pct'] < 50) & (df['mode'] == 'NOA')]
clear_df = clear_df.sort_values(by='soc_pct',ascending=True)
clear_df = clear_df.reset_index(drop=True)
print(clear_df)
print(clear_df['city'].isin(['上海']).all())
print(df['soc_pct'].describe())

print(round(df.pivot_table(values='soc_pct', index='city', columns='mode', aggfunc='mean'),1))
df.to_csv('out/day11_fleet_clean.csv',index=False,encoding='utf-8-sig')

print(pd.read_csv('out/day11_fleet_clean.csv').head(2))