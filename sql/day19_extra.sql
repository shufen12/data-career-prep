-- Day 19 夜间加练题（专门区分：什么时候直接用 WHERE/HAVING，什么时候必须用子查询）
-- 运行方式：python src/run_sql_day19.py sql/day19_extra.sql
--
-- 本题可用表与全部列名：
-- used_cars（二手车清洗表，共 15,233 行）：
-- car_name, brand, model, vehicle_age, km_driven, seller_type, fuel_type,
-- transmission_type, mileage, eng, max_power, seats, selling_price
--
-- 题目要求：
-- 在 used_cars 中，只统计「5 座（seats = 5）且为自动挡（transmission_type = 'Automatic'）」的车辆，
-- 按品牌（brand）分组统计车辆数 car_cnt 与平均售价 avg_price（用 ROUND(AVG(selling_price), 0)），
-- 要求同时满足：
--   1. 该品牌符合条件（5座+自动挡）的车辆数 >= 50 辆；
--   2. 该品牌这些车的平均售价，高于「全表所有 15,233 辆二手车（含手动/其他座位数）的总平均售价」。
-- 最终输出 3 列：brand, car_cnt, avg_price，按 avg_price 从高到低排序。

select
brand,
count(*) as car_cnt,
ROUND(AVG(selling_price),0) as avg_price
from used_cars
where seats = 5 and transmission_type = 'Automatic'
group by brand
having count(*) >=50
and avg(selling_price) > (select round(avg(selling_price),0) from used_cars)
order by avg_price desc;
