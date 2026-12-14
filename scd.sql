INSERT INTO dim_person
WITH states AS (
    SELECT person_id,branch,plan,(SELECT min(day) FROM dim_date) AS dt FROM people
    UNION ALL
    SELECT person_id,new_branch,new_plan,changed_at FROM changes
    QUALIFY row_number() OVER (PARTITION BY person_id,changed_at ORDER BY rowid DESC)=1
), actual AS (
    SELECT * FROM states
    WINDOW history AS (PARTITION BY person_id ORDER BY dt)
    QUALIFY branch IS DISTINCT FROM lag(branch) OVER history
         OR plan IS DISTINCT FROM lag(plan) OVER history
)
SELECT row_number() OVER (ORDER BY person_id,dt), person_id,name,a.branch,a.plan,dt,
       lead(dt) OVER (PARTITION BY person_id ORDER BY dt)
FROM actual a JOIN people USING(person_id);
