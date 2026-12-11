import pandas as pd
import sqlite3
df = pd.read_csv("out/car_clean.csv")
conn = sqlite3.connect("out/cars.db")
df.to_sql("used_cars", conn, if_exists="replace", index=False)
cnt = pd.read_sql_query("SELECT COUNT(*) AS n FROM used_cars", conn)
assert cnt["n"].iloc[0] == len(df), "入库行数不一致"
print("入库完成")
print(df.shape)
conn.close()