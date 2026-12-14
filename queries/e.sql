WITH historical AS (
    SELECT p.branch,sum(f.revenue) AS scd2
    FROM fact_ticket f JOIN dim_person p USING(person_sk) GROUP BY p.branch
), current_view AS (
    SELECT cur.branch,sum(f.revenue) AS scd1
    FROM fact_ticket f JOIN dim_person p USING(person_sk)
    JOIN dim_person cur ON cur.person_id=p.person_id AND cur.valid_to IS NULL
    GROUP BY cur.branch
)
SELECT branch,scd2,scd1,scd1-scd2 AS delta
FROM historical FULL JOIN current_view USING(branch) ORDER BY branch;
