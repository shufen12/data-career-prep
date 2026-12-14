with df1 as (
    select
    seller_type,
    count(*) as car_cnt,
    round(1.0*count(*) / sum(count(*)) over(), 4) as channel_share,
    round(avg(selling_price), 0) as avg_price,
    round(avg(vehicle_age), 2) as avg_age,
    round(avg(km_driven), 0) as avg_km,
    round(1.0*sum(case when transmission_type = 'Automatic' then 1 else 0 end) / count(*), 4) as auto_rate,
    round(1.0*sum(case when vehicle_age <= 3 then 1 else 0 end) / count(*), 4) as new_car_rate
    from used_cars
    group by seller_type
)
select
seller_type,
car_cnt,
channel_share,
avg_price,
round(1.0 * avg_price / min(avg_price) over (), 2) as price_vs_min,
avg_age,
avg_km,
auto_rate,
new_car_rate
from df1
order by avg_price desc;


--销售渠道为dealer的汽车最多，占了总数的62%，并且其均价最高，为87万。可能是因为其自动挡占比最高，几乎为其他两家的三倍
--即使·卖渠道为dealer的汽车准新车最少，但是其平均售价能冲到最高，更能说明自动挡车辆的价值空间更大

with df1 as (
    select
    brand,
    count(*) as brand_cnt,
    round(avg(selling_price)) as brand_avg_price
    from used_cars
    group by brand
    having count(*) >= 500
),
df2 as (
    select
    brand,
    model,
    count(*) as model_cnt,
    round(avg(selling_price), 0) as model_avg_price
    from used_cars
    group by brand, model
),
df3 as (
    select
    d1.brand,
    d1.brand_cnt,
    d1.brand_avg_price,
    row_number() over (partition by d1.brand order by d2.model_cnt desc, d2.model_avg_price desc) as brand_rank,
    d2.model,
    d2.model_cnt,
    round(1.0*d2.model_cnt / d1.brand_cnt, 4) as model_share,
    d2.model_avg_price
    from df1 as d1
    left join df2 d2
    on d1.brand = d2.brand
)
select
brand,
brand_cnt,
brand_rank,
model,
model_cnt,
model_share,
model_avg_price,
brand_avg_price,
round(1.0*model_avg_price / brand_avg_price, 2) as price_vs_brand
from df3
where brand_rank <= 3
order by brand_cnt desc, brand_rank;

--溢价率最高的几个品牌有Toyota的fortuner（1.42）还有mahindra的xuv500（1.28），虽然Renault的triber的溢价率最高（1.48），但因为其样本数量过少（12），所以参考意义不大
--下一步可以针对上面我说的这两种车型，优先给他们引流，把金融分期、深度车况认证等高毛利服务定向配给“车源 > 150 台且溢价 > 1.1x”的真高价值车型