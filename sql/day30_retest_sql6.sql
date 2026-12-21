with df1 as (
    select
    brand,
    count(*) as brand_cnt
    from used_cars
    group by brand
),
df2 as (
    select
    brand,
    count(*) as seg_cnt,
    round(1.0*count(*) / sum(count(*)) over(), 4) as mkt_seg_share,
    round(avg(selling_price),0) as seg_avg_price
    from used_cars
    where vehicle_age <= 3
    and transmission_type = 'Automatic'
    and seats >= 7
    group by brand
)
select
df1.brand,
df1.brand_cnt,
coalesce(df2.seg_cnt,0) as seg_cnt,
coalesce(df2.mkt_seg_share,0) as mkt_seg_share,
coalesce(round(1.0*df2.seg_cnt / df1.brand_cnt, 4), 0) as seg_share,
df2.seg_avg_price
from df1
left join df2
on df1.brand = df2.brand
where df1.brand_cnt >= 300
order by df1.brand_cnt desc