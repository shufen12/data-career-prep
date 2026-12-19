with df1 as ( 
    select
    brand,
    count(*) as seg_cnt,
    round(1.0*count(*) / sum(count(*)) over(),4) as mkt_seg_share,
    round(avg(selling_price),0) as seg_avg_price
    from used_cars
    where vehicle_age <= 3
    and transmission_type = 'Automatic'
    and seats >= 7
    group by brand
),
df2 as (
    select
    brand,
    count(*) as brand_cnt
    from used_cars
    group by brand
    having count(*) >= 300
)
select
df2.brand,
df2.brand_cnt,
coalesce(df1.seg_cnt,0) as seg_cnt,
coalesce(df1.mkt_seg_share,0) as mkt_seg_share,
coalesce(round(1.0*df1.seg_cnt/df2.brand_cnt,4),0) as seg_share,
df1.seg_avg_price
from df2
left join df1
on df1.brand = df2.brand
order by df2.brand_cnt desc