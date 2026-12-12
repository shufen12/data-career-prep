--第一题
with brand_stat as (
    select
     brand,
     count(*) as car_cnt,
     round(avg(selling_price), 0) as avg_price,
     sum(case when transmission_type = 'Automatic' then 1 else 0 end) as auto_cnt,
     round(1.0* sum(case when transmission_type = 'Automatic' then 1 else 0 end) / count(*), 4) as auto_rate
    from used_cars
    group by brand
    having count(*) >= 300 
)
select
    brand,
    car_cnt,
    avg_price,
    auto_cnt,
    auto_rate,
    round(1.0*car_cnt / sum(car_cnt) over(), 4) as market_share,
    round(
           1.0 * SUM(car_cnt) OVER (ORDER BY car_cnt DESC rows between unbounded preceding and current row)
           / SUM(car_cnt) OVER (),
           4
       ) AS cum_share
from brand_stat
order by car_cnt desc;

--第二题
with age_band as (
    select
        case when vehicle_age <=3 then '0-3年准新车'
        when vehicle_age between 4 and 7 then '4-7年主流车'
        else '8年以上老车' end as age_group,
        transmission_type,
        selling_price,
        km_driven
    from used_cars
    where seats = 5
    and fuel_type in ('Petrol', 'Diesel')
),
group_stat as (
    select
    count(*) as car_cnt,
    round(avg(selling_price), 0) as avg_price,
    round(avg(km_driven), 0) as avg_km,
    age_group,
    transmission_type
    from age_band
    group by age_group, transmission_type
)
select
    car_cnt,
    age_group,
    transmission_type,
    avg_price,
    avg_km,
    round(1.0*car_cnt / sum(car_cnt) over(partition by age_group), 4) as trans_share,
    round( 1.0*avg_price / min(avg_price) over(partition by age_group), 2) as price_vs_min
from group_stat
order by age_group, avg_price desc;

--结合六列数据发现，虽然自动车的占比可能只有手动挡的三分之一，但平均价格一般都是最低价的两道三倍。说明自动挡的市场潜力很大。
--准新车自动挡的平均售价与主流车的平均售价差异不大，但公里数主流车是准新车的两倍多。猜测可能是因为主流车里面有个别豪车卖的很贵，拉高了均价
--下一步可以为自动挡车型的准新车与主流车提供更大的流量与金融服务。

--第三题
with auto_band as (
    select
        case when vehicle_age <=3 then '0-3年准新车'
        when vehicle_age between 4 and 7 then '4-7年主流车'
        end as age_group,
        brand,
        selling_price
    from used_cars
    where transmission_type = 'Automatic'
    and fuel_type in ('Petrol', 'Diesel')
    and vehicle_age <= 7
    and seats = 5
)
select
    age_group,
    count(*) as total_cnt,
    sum(case when brand in ('BMW', 'Mercedes-Benz', 'Audi', 'Jaguar', 'Land Rover', 'Volvo') then 1 else 0 end) as lux_cnt,
    1.0*sum(case when brand in ('BMW', 'Mercedes-Benz', 'Audi', 'Jaguar', 'Land Rover', 'Volvo') then 1 else 0 end) / count(*) as lux_share,
    round(1.0*avg(case when brand in ('BMW', 'Mercedes-Benz', 'Audi', 'Jaguar', 'Land Rover', 'Volvo') then selling_price end), 0) as lux_avg_price,
    round(1.0*avg(case when brand not in ('BMW', 'Mercedes-Benz', 'Audi', 'Jaguar', 'Land Rover', 'Volvo') then selling_price end), 0) as non_lux_avg_price
    from auto_band
    group by age_group
    order by count(*) desc;

    --主流车里面豪车的数量是准新车的四倍，但主流车豪车的均价（差不多280万）却低远远于准新车的均价（将近470万）
    --而两者非豪车的价格相差不大。
    --说明并不是主流车的豪车拉高了均价。而是主流车里豪车的数量远远超过准新车的。从而使两者的均价差不多。