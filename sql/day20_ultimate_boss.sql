select
t.hw_version,
t.city,
t.car_id,
t.frame_id,
t.weather,
t.ego_speed,
t.min_ttc,
t.rn,
case when t.min_ttc <1 then '极危' when t.min_ttc <2 then '中危' else '低危' end as ttc_level
from (
    select
    rcf.hw_version,
    rcf.city,
    rf.car_id,
    rf.frame_id,
    rf.weather,
    rf.ego_speed,
    rf.min_ttc,
    row_number() over (partition by rcf.hw_version order by rf.min_ttc) as rn
    from road_frames as rf
    left join (select distinct upper(trim(car_id)) AS car_id,hw_version,city from raw_car_cfg) as rcf
    on rf.car_id = rcf.car_id
    where exists (select 1 from car_maintenance as cm where cm.car_id = rf.car_id and last_check_date >= '2026-11-28') 
    and rf.min_ttc is not null 
    and rf.ego_speed > (select avg(ego_speed) from road_frames)
    )as t
where t.rn <= 2
order by t.hw_version,t.rn;

--三帧极度危险都来自上海，可能说明上海路况更复杂
--版本为hw2.0的车辆，极度危险的帧数最多，下一步可以先检查一下版本为hw2.0的车
--这六帧中雨天的帧数占四帧，下一步需要优化在雨天情景下的传感器采集