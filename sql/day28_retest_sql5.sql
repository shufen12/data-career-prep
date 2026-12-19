-- Day 28 晚间加餐重测｜M7 SQL5：主流品牌 Top3 车型（红区｜零 AI 独立盲写）
-- 数据库：out/cars.db（SQLite）｜表名：used_cars
-- 请勿偷看 sql/day23_m7_sql4_5.sql，独立写完后本地运行或直接保存交给我验。
with df1 as (
    select
    brand,
    round(avg(selling_price),0) as brand_avg_price,
    count(*) as brand_cnt
    from used_cars
    group by brand
    having count(*) >= 500
),
df2 as (
    select
    brand,
    model,
    count(*) as model_cnt,
    round(avg(selling_price),0) as model_avg_price,
    row_number() over (partition by brand order by count(*) desc, avg(selling_price) desc) as brand_rank
    from used_cars
    group by brand, model
)
select
d1.brand,
d1.brand_cnt,
d2.brand_rank,
d2.model,
d2.model_cnt,
round(1.0*d2.model_cnt/d1.brand_cnt,4) as model_share,
d2.model_avg_price,
d1.brand_avg_price,
round(1.0*d2.model_avg_price/d1.brand_avg_price,2) as price_vs_brand
from df2 as d2
join df1 as d1
on d2.brand = d1.brand
where d2.brand_rank <= 3
order by d1.brand_cnt desc, d2.brand_rank