SELECT
road_type,
weather,
COUNT(*) AS total_frames,
AVG(is_takeover) AS takeover_rate,
COUNT(min_ttc) AS valid_ttc_frames
FROM road_frames
WHERE (ego_speed BETWEEN 0 AND 160) AND (road_type IS NOT NULL)
GROUP BY road_type, weather
HAVING COUNT(*) >= 20 AND AVG(is_takeover) >0.1
ORDER BY takeover_rate DESC
LIMIT 3;


SELECT
COUNT(*) AS car_cnt,
AVG(selling_price) AS avg_price,
MAX(selling_price) AS max_price,
CASE 
WHEN vehicle_age <= 3 THEN '0-3年'
WHEN vehicle_age <=6 THEN '4-6年'
ELSE '7年以上' END AS age_group
FROM
used_cars
WHERE
(transmission_type = 'Manual' OR transmission_type = 'Automatic') AND (selling_price > 0)
GROUP BY age_group
ORDER BY avg_price DESC;