with seg_stats as (
    select
    fuel_type,
    transmission_type,
    count(*) as car_cnt,
    sum(selling_price) as total_rev,
    round(avg(selling_price), 2) as avg_price
    from used_cars
    where vehicle_age between 3 and 8
    and selling_price is not null
    group by fuel_type, transmission_type
    having count(*) >= 50
)
select
fuel_type,
transmission_type,
car_cnt,
total_rev,
avg_price,
round(100.0*car_cnt / sum(car_cnt) over (partition by fuel_type), 2) as cnt_pct,
round(100.0*total_rev / sum(total_rev) over (partition by fuel_type), 2) as rev_pct,
row_number() over (partition by fuel_type order by total_rev desc) as rn
from seg_stats
order by fuel_type, rn


--燃油类型为CNG的车全为手动挡
--手动挡的车车源占比都是明显高于自动挡（手动挡的占比率大概是自动挡的3.5倍）
--燃油类型为diesel，变速箱为手动挡的车最多，有4381辆
--流量与车贷金融资源应重点向高客单的柴油自动挡倾斜，不能只按车源数量给手动挡堆曝光。