--第一题
with clean_used_cars as (
    select 
    fuel_type,
    car_name,
    vehicle_age,
    selling_price,
    row_number() over (partition by fuel_type order by selling_price desc) as rn,
    dense_rank() over (partition by fuel_type order by selling_price desc) as drk
    from used_cars
    where selling_price is not null
    and vehicle_age <= 5
)
select
fuel_type,
    car_name,
    vehicle_age,
    selling_price,
    rn,
    drk
from clean_used_cars
where rn <= 3
order by fuel_type, rn;

--第二题
with brand_stats as (
    select
      brand,
      car_name,
      vehicle_age,
      transmission_type,
      selling_price,
      count(*) over (partition by brand) as brand_cnt,
      avg(selling_price) over (partition by brand) as brand_avg_price
    from used_cars
),
high_premium as (
    select
      brand,
      car_name,
      vehicle_age,
      transmission_type,
      selling_price,
      brand_cnt,
      brand_avg_price,
      row_number() over (partition by brand order by round(1.0 * selling_price / brand_avg_price,2) desc) as rn
      from brand_stats
      where selling_price > 2 * brand_avg_price
      and brand_cnt >= 200
),
ranked as (
    select
      brand,
      car_name,
      vehicle_age,
      transmission_type,
      selling_price,
      brand_cnt,
      brand_avg_price,
      round(1.0 * selling_price / brand_avg_price,2) as price_ratio,
      rn
    from high_premium
    where rn <= 2
)
select
    brand,
    car_name,
    vehicle_age,
    transmission_type,
    selling_price,
    round(brand_avg_price, 0) as brand_avg_price,
    price_ratio,
    rn
from ranked
order by 1.0 * selling_price / brand_avg_price desc;

--Mercedes-Benz 品牌的溢价最极端，足足有5.23倍
--豪车的溢价是最多的
--下一步优先查看这些豪车的定价是不是虚高，车本身有没有异常