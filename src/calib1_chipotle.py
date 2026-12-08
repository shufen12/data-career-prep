import pandas as pd
import numpy as np

df = pd.read_csv("data/chipotle.tsv",sep='\t')
# df = df.drop_duplicates(keep='last')
# print(df)
df['price_num'] = df['item_price'].str.replace('$','').str.strip().astype(float)
assert (df['price_num'].notna()).all() and ((df['price_num'] > 0)).all()

print(df['order_id'].nunique())
print(df['item_name'].nunique())

summary1 = df.groupby(['item_name'], as_index=False).agg(
    卖出总份数=('quantity', 'sum')
)
summary1 = summary1.sort_values(by='卖出总份数', ascending=False).reset_index(drop=True)
print(summary1.head(3))

df['unit_price'] = df['price_num'] / df['quantity']
df_high = df[df['unit_price'] > 10]
print(df_high['item_name'].nunique())
df_high = df_high.sort_values('unit_price', ascending=False)
print(df_high.head(3)[['item_name', 'unit_price','quantity','price_num']])

print(round(df['price_num'].sum(),2))
summary2 = df.groupby(['order_id'], as_index=False).agg(
    总价=('price_num', 'sum')
)
summary2['总价'] = round(summary2['总价'],2)
print(f"总价平均值：{round(summary2['总价'].mean(), 2)}")
summary2 = summary2.sort_values(by='总价', ascending=False).reset_index(drop=True)

print(summary2)

#卖的最好的才是 Chicken Bowl，卖出了761份，可以考虑多进点货
#总营收为34500.16美元
#