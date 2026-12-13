-- (c) Filial uzre gelirin ayliq artim faizi (LAG)
WITH monthly AS (
    SELECT b.branch_name, d.month, SUM(f.amount) AS revenue
    FROM fact_visit f
    JOIN dim_date d ON d.date_key = f.date_key
    JOIN dim_branch b ON b.branch_key = f.branch_key
    GROUP BY b.branch_name, d.month
)
SELECT branch_name, month, revenue,
       LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month) AS previous_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month))
             / LAG(revenue) OVER (PARTITION BY branch_name ORDER BY month), 2) AS growth_percent
FROM monthly
ORDER BY branch_name, month
