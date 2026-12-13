-- (b) Her ayin en cox ziyaret olunan top-3 mesqi (RANK, beraber yer alanlar eyni reqem alir)
SELECT d.month, w.title, COUNT(*) AS visits,
       RANK() OVER (PARTITION BY d.month ORDER BY COUNT(*) DESC) AS place
FROM fact_visit f
JOIN dim_date d ON d.date_key = f.date_key
JOIN dim_workout w ON w.workout_key = f.workout_key
GROUP BY d.month, w.title
QUALIFY place <= 3
ORDER BY d.month, place, w.title
