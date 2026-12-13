-- (d) Hec vaxt istifade olunmamis mesqler (anti-join)
SELECT w.item_id, w.title, w.category
FROM dim_workout w
LEFT JOIN fact_visit f ON f.workout_key = w.workout_key
WHERE f.event_id IS NULL
ORDER BY w.item_id
