WITH monthly AS (
    SELECT branch,month_start,count(*) AS events,sum(revenue) AS revenue
    FROM fact_ticket JOIN dim_date ON event_date=day
    GROUP BY branch,month_start
)
SELECT * FROM monthly ORDER BY branch,month_start;
