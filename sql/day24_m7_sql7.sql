-- Day 24｜M7 SQL 7：主流 5 座汽柴油车龄折旧曲线与逐年环比降幅（红区｜零 AI 独立完成）
    select
    fuel_type,
    vehicle_age,
    count(*) as car_cnt,
    round(avg(selling_price), 0) as avg_price,
    lag(round(avg(selling_price),0)) over (partition by fuel_type order by vehicle_age) as prev_age_price,
    round(1.0*(avg(selling_price) - lag(avg(selling_price),1) over (partition by fuel_type order by vehicle_age)) / lag(avg(selling_price),1) over (partition by fuel_type order by vehicle_age), 4) as yoy_price_chg,
    round(1.0*avg(selling_price) / first_value(avg(selling_price)) over(partition by fuel_type order by vehicle_age),4) as price_vs_2yr
    from used_cars
    where fuel_type in ('Diesel', 'Petrol')
    and vehicle_age between 2 and 10
    and seats = 5
    group by fuel_type, vehicle_age
    having count(*) >= 200
    order by fuel_type, vehicle_age;

--这次选取范围为used_cars表里，车龄在2-10年间的五座柴油或者汽油车。
--对于柴油车来说，其2-10年的残值比为645276/1591175=0.4055,而汽油车的2-10年的残值比为322416/799708=0.404,二者的相差不算大。
--对于折旧曲线来说柴油车在2-3年跌的最狠，一年跌了将近30%（28.53%）而汽油车第3-4年的价格居然不将反增可能是数据填充错误或者是有高价豪车充当在其中
--下一步将3-4年的汽油车按照年龄和品牌分类，排查是否有异常数据；
--查 2 年 vs 3 年柴油车的品牌/豪车占比，区分是“真实首年大折旧”还是“2 年柴油车里豪车结构偏高
--可执行建议：车龄越小的车贬值的越快，适合快进快出，严控压库天数。风险较大。如果有足够的客源与资金，可以多购入低车龄的二手车。
--如果求稳，则可以购买一些4-5年左右的柴油车（这类车贬值速度较慢，较稳定），和8-9年的汽油车（低预算刚需走量池，但需防老车车况风险）。