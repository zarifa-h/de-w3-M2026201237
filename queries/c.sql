WITH monthly AS (
    SELECT branch,month_start,count(*) AS events,sum(revenue) AS revenue
    FROM fact_ticket JOIN dim_date ON event_date=day
    GROUP BY branch,month_start
), previous AS (
    SELECT *,lag(revenue) OVER (PARTITION BY branch ORDER BY month_start) AS prior
    FROM monthly
)
SELECT branch,month_start,revenue,prior,
       round(100*(revenue-prior)/nullif(prior,0),2) AS growth_pct
FROM previous ORDER BY branch,month_start;
