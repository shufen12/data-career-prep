-- Day 19 终极 Boss 综合题（串联：脏表去重子查询 + LEFT JOIN + LAG 开窗 + 派生表过滤）
-- 运行方式：python src/run_sql_day19.py sql/day19_boss.sql
--
-- 本题可用表与全部列名：
-- 1. road_frames（路测明细，已洗净）：
--    frame_id, car_id, timestamp, weather, road_type, ego_speed, min_ttc, is_takeover
-- 2. raw_car_cfg（⚠️ 原始脏配置表！car_id 含大小写混杂、前后空格且 C02 有重复行）：
--    car_id, hw_version, sensor_suite, city
--
-- 题目要求：
-- 用 1 条 SQL 找出「上海（Shanghai）车队」里，每辆车按 timestamp 升序后，
-- 相邻两帧车速骤降超过 20 km/h（即 上一帧车速 - 当前车速 > 20）的急减速帧，
-- 最终输出 8 列：
-- car_id, hw_version, city, frame_id, timestamp, prev_speed, ego_speed, speed_drop
-- 其中 speed_drop = ROUND(prev_speed - ego_speed, 2)，按 speed_drop 降序取前 10 条。
select
t.car_id,
t.hw_version,
t.city,
t.frame_id,
t.timestamp,
t.prev_speed,
t.ego_speed,
ROUND(t.prev_speed - t.ego_speed, 2) as speed_drop
from (
    select
        a.car_id,
        b.hw_version,
        b.city,
        a.frame_id,
        a.timestamp,
        a.ego_speed,
        lag(ego_speed) over (partition by a.car_id order by a.timestamp) as prev_speed
    from road_frames a
    left join (
        select
            DISTINCT UPPER(TRIM(car_id)) as car_id,
            hw_version,
            city
        from raw_car_cfg
    ) as b
    on a.car_id = b.car_id
) as t
where t.prev_speed is not null 
and ROUND(t.prev_speed - t.ego_speed, 2) > 20
and t.city = 'Shanghai'
order by speed_drop desc
limit 10;