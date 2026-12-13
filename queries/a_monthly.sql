-- (a) Filial uzre ayliq ziyaret sayi ve gelir (CTE)
WITH monthly AS (
    SELECT b.branch_name, d.month,
           COUNT(*) AS visits,
           SUM(f.amount) AS revenue
    FROM fact_visit f
    JOIN dim_date d ON d.date_key = f.date_key
    JOIN dim_branch b ON b.branch_key = f.branch_key
    GROUP BY b.branch_name, d.month
)
SELECT branch_name, month, visits, revenue
FROM monthly
ORDER BY branch_name, month
