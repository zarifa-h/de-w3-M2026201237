SELECT i.* FROM dim_item i
ANTI JOIN fact_ticket f USING(item_id)
ORDER BY item_id;
