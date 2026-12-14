# Kinoteatr satışları · Həftə 3

Zərifə Zalova · M2026201237 · M656a

[Hesabat](REPORT.md) · [Qərarlar](DECISIONS.md) · [SQL](queries) · [AI istifadəsi](AI_USAGE.md)

Python 3.11 ilə layihənin kökündə icra edin. Generator tam ədəd qəbul etdiyi üçün M prefiksi çıxarılır.

~~~sh
python -m pip install -r requirements.txt
python gen_w3.py 2026201237
python report.py
~~~

Hər icrada DuckDB yaddaşda yenidən qurulur. report.py nəticələri və ən yavaş sorğuya uyğun queries/f.sql faylını yeniləyir. Vaxtlar sistemdən asılıdır.

## Ulduz sxemi

```mermaid
erDiagram
    dim_person ||--o{ fact_ticket : person_sk
    dim_item ||--o{ fact_ticket : item_id
    dim_date ||--o{ fact_ticket : event_date
    dim_branch ||--o{ fact_ticket : branch
    fact_ticket {
        int event_id PK
        int person_sk FK
        int item_id FK
        date event_date FK
        string branch FK
        int quantity
        decimal revenue
    }
    dim_person {
        int person_sk PK
        int person_id
        string name
        string branch
        string plan
        date valid_from
        date valid_to
    }
    dim_date {
        date day PK
        date month_start
        int weekday
    }
    dim_item {
        int item_id PK
        string title
        string category
        decimal price
    }
    dim_branch {
        string branch PK
    }
```
