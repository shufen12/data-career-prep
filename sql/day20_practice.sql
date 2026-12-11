select
    car_id,
    count(*) as total_frames,
    round(avg(ego_speed),2) as avg_speed,
    round(avg(ego_speed) - (select avg(ego_speed) from road_frames),2) as speed_gap
from road_frames
where car_id in (select car_id from car_cfg where hw_version in ('HW2.0', 'HW3.0'))
group by car_id
having avg(ego_speed) > (select avg(ego_speed) from road_frames)
order by speed_gap desc;


select
fuel_type,
count(*) as car_cnt,
round(avg(km_driven),0) as avg_km,
round(avg(selling_price),0) as avg_price
from used_cars
where transmission_type = 'Manual' and vehicle_age <=8
group by fuel_type
having count(*) >= 100 and avg(selling_price) < (select avg(selling_price) from used_cars)
order by avg_price asc;

select
t.sensor_suite,
t.city,
t.car_id,
t.frame_id,
t.weather,
t.min_ttc,
t.rn
from (
    select
    rf.weather,
    cc.city,
    cc.sensor_suite,
    rf.car_id,
    rf.min_ttc,
    rf.frame_id,
   row_number() over (partition by cc.sensor_suite order by rf.min_ttc) as rn
    from road_frames as rf
    left join car_cfg as cc 
    on rf.car_id = cc.car_id
    where rf.min_ttc is not null
    ) as t
where t.rn <= 3
order by t.sensor_suite, t.rn asc;