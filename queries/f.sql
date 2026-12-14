EXPLAIN ANALYZE WITH sales AS (
    SELECT month_start,item_id,title,sum(revenue) AS revenue
    FROM fact_ticket JOIN dim_item USING(item_id) JOIN dim_date ON event_date=day
    GROUP BY month_start,item_id,title
)
SELECT *,dense_rank() OVER (PARTITION BY month_start ORDER BY revenue DESC) AS position
FROM sales QUALIFY position <= 3 ORDER BY month_start,position,item_id;

CREATE INDEX ix_fact ON fact_ticket(item_id);
EXPLAIN ANALYZE WITH sales AS (
    SELECT month_start,item_id,title,sum(revenue) AS revenue
    FROM fact_ticket JOIN dim_item USING(item_id) JOIN dim_date ON event_date=day
    GROUP BY month_start,item_id,title
)
SELECT *,dense_rank() OVER (PARTITION BY month_start ORDER BY revenue DESC) AS position
FROM sales QUALIFY position <= 3 ORDER BY month_start,position,item_id;
