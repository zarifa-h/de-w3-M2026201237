WITH leaders AS (
    SELECT person_id,count(*) AS changes_count FROM changes
    GROUP BY person_id
    QUALIFY rank() OVER (ORDER BY count(*) DESC)=1
)
SELECT l.changes_count,p.* FROM dim_person p JOIN leaders l USING(person_id)
ORDER BY person_id,valid_from;
