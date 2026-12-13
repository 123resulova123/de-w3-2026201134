-- (e) Filial uzre gelir: SCD 2 (ziyaret vaxtindaki filial) ve SCD 1 (cari filial)
WITH scd2 AS (
    SELECT m.branch, SUM(f.amount) AS revenue
    FROM fact_visit f
    JOIN dim_member m ON m.member_key = f.member_key
    GROUP BY m.branch
),
scd1 AS (
    SELECT cur.branch, SUM(f.amount) AS revenue
    FROM fact_visit f
    JOIN dim_member m ON m.member_key = f.member_key
    JOIN dim_member cur ON cur.person_id = m.person_id AND cur.is_current
    GROUP BY cur.branch
)
SELECT scd2.branch,
       scd2.revenue AS scd2_revenue,
       scd1.revenue AS scd1_revenue,
       scd1.revenue - scd2.revenue AS difference
FROM scd2
JOIN scd1 ON scd1.branch = scd2.branch
ORDER BY scd2.branch
