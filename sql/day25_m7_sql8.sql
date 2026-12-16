with df1 as (
    select
    brand,
    case when avg(selling_price) >= 1900000 then 1 else 0 end as is_lux
    from used_cars
    group by brand
),
df2 as (
    select
    u.fuel_type,
    u.vehicle_age,
    count(*) as car_cnt,
    round(avg(u.selling_price), 0) as all_avg_price,
    round(lag(avg(u.selling_price),1) over (partition by u.fuel_type order by u.vehicle_age), 4) as all_yoy_chg,
    sum(case when d1.is_lux = 1 then 1 else 0 end) as lux_cnt,
    round(1.0*sum(case when d1.is_lux = 1 then 1 else 0 end) / count(*), 4) as lux_rate,
    round(avg(case when d1.is_lux = 0 then u.selling_price end), 0) as non_lux_avg_price
    from used_cars as u
    join df1 as d1
    on u.brand = d1.brand
    where u.seats = 5
    and u.fuel_type in ('Petrol', 'Diesel')
    and u.vehicle_age between 2 and 10
    group by u.fuel_type, u.vehicle_age
    having count(*) >= 200 
)
select
fuel_type,
vehicle_age,
car_cnt,
all_avg_price,
round(1.0*(all_avg_price - all_yoy_chg) / all_yoy_chg, 4) as all_yoy_chg,
lux_cnt,
lux_rate,
non_lux_avg_price,
round(1.0*(non_lux_avg_price - lag(non_lux_avg_price, 1) over (partition by fuel_type order by vehicle_age)) / lag(non_lux_avg_price, 1) over (partition by fuel_type order by vehicle_age), 4) as non_lux_yoy_chg
from df2
order by fuel_type, vehicle_age;

--1.在剔除掉豪车的均价后，汽油车3-4年的均价环比率从+3.92%--5.17%，柴油2-3年从-28.53% -> -15.74%，4-5年从-6.98% -> -13.05%，柴油车的10年残值率为32.20%，汽油车的为37.69%
-- 2.汽油 3→4 年：豪车占比从 0.92%（9 台）跳升至 2.36%（26 台，上升 1.44 个百分点），所以导致3-4年的均价环比率不降反增；
-- 柴油 2→3 年：豪车占比从 13.50%（37 台）跌至 7.89%（48 台），导致全量2-3年的均价环比率降了 28.53%，是普通车（-15.74%）的 1.8 倍；
-- 柴油 4→10 年：豪车占比一路飙升至 34.48%（80/232），把 10 年柴油全量均价硬抬到 64.5 万（几乎是普通柴油车 33.4 万 的两倍），这才制造了“柴油和汽油一样保值”的假象。
--3.可执行动作：定价评估口径与看板曲线必须强行按「豪车 vs 普通车」拆层展示，严禁用全量均价给普通车估价
--比如 10 年普通柴油车若误按全量均价 64.5 万 估值，会比普通车真实均价 33.4 万 高估近一倍
--普通家用车稳健池优先配置更保值的普通汽油车；同时注明本表为挂牌均价、未控单一车型与公里数，后续需结合车况/公里数复核单车定价