-- Day 19 加练综合题（专门巩固：子查询 / NOT EXISTS / 多表 LEFT JOIN + 窗口函数）
-- 运行方式：python src/run_sql_day19.py sql/day19_drill.sql
--
-- 可用表结构：
-- 1. road_frames:     frame_id, car_id, timestamp, weather, road_type, ego_speed, min_ttc, is_takeover
-- 2. car_cfg:         car_id, hw_version, sensor_suite, city
-- 3. car_maintenance: car_id, last_check_date, workshop
-- 4. used_cars:       car_name, brand, model, vehicle_age, km_driven, seller_type, fuel_type,
--                     transmission_type, mileage, eng, max_power, seats, selling_price

-- 综合题 1（标量子查询 + IN 子查询，不写 JOIN）：
-- 从 road_frames 找出「ego_speed 高于全表平均车速」且「属于深圳（Shenzhen）车队」的帧，
-- 输出 frame_id, car_id, weather, ego_speed, min_ttc，按 ego_speed 降序取前 5 条。
SELECT 
frame_id,
car_id,
weather,
ego_speed,
min_ttc
FROM road_frames
WHERE ego_speed>(
    SELECT AVG(ego_speed)
    FROM road_frames
)
    AND car_id IN(
        SELECT car_id
        FROM car_cfg
        WHERE city = 'Shenzhen'
    )
ORDER BY ego_speed DESC
LIMIT 5;
-- 综合题 2（NOT EXISTS + SELECT 1 实战）：
-- 用 NOT EXISTS (SELECT 1 ...) 从 car_cfg 找出「从未在 car_maintenance 做过保养」的车辆，
-- 输出 car_id, hw_version, city。
SELECT
car_id,
hw_version,
city
FROM car_cfg AS a
WHERE NOT EXISTS(
    SELECT 1
    FROM car_maintenance AS b
    WHERE a.car_id = b.car_id
);

-- 综合题 3（多表 LEFT JOIN + 窗口函数 ROW_NUMBER + 派生表子查询）：
-- 把 road_frames（别名 a）LEFT JOIN car_cfg（别名 b），过滤掉 min_ttc 为空的帧，
-- 找出每个城市（b.city）里 min_ttc 最小（最危险）的前 2 帧，
-- 最终输出 6 列：city, hw_version, frame_id, car_id, min_ttc, risk_rank。
select
t.city,
t.hw_version,
t.frame_id,
t.car_id,
t.min_ttc,
t.risk_rank
from (
    select
        b.city,
        b.hw_version,
        a.frame_id,
        a.car_id,
        a.min_ttc,
        row_number() over(partition by b.city order by a.min_ttc) as risk_rank
        from road_frames as a
        left join car_cfg as b
            on a.car_id = b.car_id
        where a.min_ttc is not null
) as t
where t.risk_rank < 3
order by t.risk_rank;