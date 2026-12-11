select
t.car_id,
t.hw_version,
t.city,
t.frame_id,
t.timestamp,
t.weather,
t.prev_speed,
t.ego_speed,
round((t.prev_speed - t.ego_speed),2) as speed_drop,
case when t.prev_speed - t.ego_speed >= 90 then '极高危' else '高危' end as risk_level
from (
    select
        rf.car_id,
        rcc.hw_version,
        rcc.city,
        rf.frame_id,
        rf.timestamp,
        rf.weather,
        rf.ego_speed,
        lag(rf.ego_speed) over (partition by rf.car_id order by rf.timestamp) as prev_speed
    from road_frames as rf
    left join (SELECT DISTINCT UPPER(TRIM(car_id)) as car_id, hw_version, city from raw_car_cfg) as rcc
    on rcc.car_id = rf.car_id
    where not exists (
        select 1
        from car_maintenance as cm
        where cm.car_id = rf.car_id
    )
) as t
where t.prev_speed - t.ego_speed > 20 and t.prev_speed is not null
order by speed_drop desc
limit 8;

--大部分没有做维修的车都处于极高危（75%），建议车还是常维修
--出现极高危的6帧数里面有4帧是雨雾天气
--c02，c04车辆出现了三帧的极高危，建议重点排查