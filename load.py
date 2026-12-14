from pathlib import Path
from sqlalchemy import create_engine, text

def load(c):
    for name in ('people', 'items', 'events', 'changes'):
        # Only fixed internal identifiers enter the SQL string.
        path = Path(f'kinoteatr_{name}_2026201237.csv')
        c.execute(text(f'CREATE TEMP TABLE {name} AS SELECT * FROM read_csv_auto(:path)'), {'path': str(path)})
    c.execute(text(Path('schema.sql').read_text(encoding='utf8')))
    c.execute(text('INSERT INTO dim_item SELECT * FROM items'))
    c.execute(text('INSERT INTO dim_branch SELECT DISTINCT branch FROM events'))
    lo, hi = c.execute(text('SELECT min(event_date), max(event_date) FROM events')).one()
    c.execute(text("""INSERT INTO dim_date
        SELECT d, date_trunc('month',d), isodow(d)
        FROM range(CAST(:lo AS DATE), CAST(:hi AS DATE) + 1, INTERVAL 1 DAY) t(d)"""),
        dict(lo=lo, hi=hi))
    c.execute(text(Path('scd.sql').read_text(encoding='utf8')))
    c.execute(text("""INSERT INTO fact_ticket
        SELECT e.event_id,p.person_sk,e.item_id,e.branch,e.event_date,e.quantity,
               e.quantity*i.price
        FROM events e JOIN dim_item i USING(item_id)
        JOIN dim_person p ON p.person_id=e.person_id
          AND e.event_date>=p.valid_from
          AND (e.event_date<p.valid_to OR p.valid_to IS NULL)"""))
    assert c.scalar(text('SELECT count(*) FROM fact_ticket')) == 25000
    assert c.scalar(text('SELECT count(*) FROM dim_person WHERE valid_to IS NULL')) == 800

if __name__ == '__main__':
    with create_engine('duckdb://').begin() as conn:
        load(conn)
        print('OK')
