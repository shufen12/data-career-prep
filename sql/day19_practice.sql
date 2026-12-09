-- Day 19 SQL 真库实战（JOIN + 窗口函数/子查询）
-- 运行方式：在终端执行 python src/run_sql_day19.py
--
-- 可用表结构：
-- 1. road_frames: frame_id, car_id, timestamp, weather, road_type, ego_speed, min_ttc, is_takeover
-- 2. car_cfg:     car_id, hw_version, sensor_suite, city
-- 3. used_cars:   car_name, brand, model, vehicle_age, km_driven, seller_type, fuel_type,
--                 transmission_type, mileage, eng, max_power, seats, selling_price

-- 第 1 题：多表 LEFT JOIN + 分组聚合（不同 hw_version 的总帧数、接管率、有效 min_ttc 均值，按接管率降序）
SELECT
COUNT(*) AS total_frames,
ROUND(AVG(is_takeover),4) AS takeover_rate,
ROUND(AVG(min_ttc),2) AS avg_ttc,
hw_version
FROM
road_frames
    LEFT JOIN car_cfg ON road_frames.car_id = car_cfg.car_id
GROUP BY hw_version
ORDER BY takeover_rate DESC;

-- 第 2 题：窗口函数 + 派生表子查询（每种 transmission_type 里 selling_price 最高的前 2 款车）
SELECT 
*
FROM (
    SELECT transmission_type,
           car_name,
           vehicle_age,
           selling_price,
           ROW_NUMBER() OVER (PARTITION BY transmission_type ORDER BY selling_price DESC) AS price_rank
    FROM used_cars
) AS t
WHERE t.price_rank <= 2;
