# Kinoteatr · M2026201237

Tamaşaçı bir əməliyyatda eyni filmə bir və ya bir neçə bilet alır. Satış filialı hadisədə qeyd olunur. Gəlir bilet sayı ilə filmin vahid qiymətinin hasilidir. Tamaşaçının üzvlük filialı və planı zamanla dəyişə bilər.

**Dənəvərlik** — fact_ticket cədvəlində bir sətir bir event_id üzrə satış əməliyyatıdır.

## Cədvəllərin ölçüsü


- people — 800

- items — 300

- events — 25000

- changes — 47

- dim_date — 332

- dim_person — 840

- dim_item — 300

- dim_branch — 3

- fact_ticket — 25000


## [Ən çox dəyişiklik qeydi olan tamaşaçıların versiyaları](queries/history.sql)


changes_count | person_sk | person_id | name | branch | plan | valid_from | valid_to
--- | --- | --- | --- | --- | --- | --- | ---
2 | 410 | 392 | tamaşaçı_392 | Binəqədi | standart | 2026-01-01 | 2026-11-01
2 | 411 | 392 | tamaşaçı_392 | Nəsimi | premium | 2026-11-01 | —

Cəmi 2 sətir.


## [Satış filialı üzrə aylıq əməliyyatlar və gəlir](queries/a.sql)


branch | month_start | events | revenue
--- | --- | --- | ---
Binəqədi | 2026-01-01 | 797 | 40823.92
Binəqədi | 2026-02-01 | 781 | 40540.69
Binəqədi | 2026-03-01 | 802 | 44482.62
Binəqədi | 2026-04-01 | 751 | 37463.05
Binəqədi | 2026-05-01 | 788 | 41216.19

Cəmi 33 sətir.


## [Aylıq gəlir üzrə ilk üç yer](queries/b.sql)


month_start | item_id | title | revenue | position
--- | --- | --- | --- | ---
2026-01-01 | 218 | film_218 | 1266.50 | 1
2026-01-01 | 66 | film_66 | 1209.90 | 2
2026-01-01 | 11 | film_11 | 1174.80 | 3
2026-02-01 | 4 | film_4 | 1798.69 | 1
2026-02-01 | 111 | film_111 | 1523.97 | 2

Cəmi 33 sətir.


## [Satış filialında aylıq gəlir artımı (%)](queries/c.sql)


branch | month_start | revenue | prior | growth_pct
--- | --- | --- | --- | ---
Binəqədi | 2026-01-01 | 40823.92 | — | —
Binəqədi | 2026-02-01 | 40540.69 | 40823.92 | -0.69
Binəqədi | 2026-03-01 | 44482.62 | 40540.69 | 9.72
Binəqədi | 2026-04-01 | 37463.05 | 44482.62 | -15.78
Binəqədi | 2026-05-01 | 41216.19 | 37463.05 | 10.02

Cəmi 33 sətir.


## [Satılmamış filmlər](queries/d.sql)


item_id | title | category | price
--- | --- | --- | ---

Cəmi 0 sətir.


## [Üzvlük filialına görə gəlir fərqi (SCD 1 − SCD 2)](queries/e.sql)


branch | scd2 | scd1 | delta
--- | --- | --- | ---
Binəqədi | 423566.29 | 422052.61 | -1513.68
Nəsimi | 388740.75 | 385314.91 | -3425.84
Yasamal | 467240.74 | 472180.26 | 4939.52

Cəmi 3 sətir.


İlk ayın müqayisə bazası yoxdur. Bütün filmlər satılıb. Üzvlük filialı dəyişəndə SCD 1 əvvəlki satışları da yeni filiala keçirir. SCD 2 həmin dövrün portfelini, SCD 1 isə bugünkü müştəri qruplarını göstərir. Ümumi gəlir dəyişmir.

## [İndeks sınağı](queries/f.sql)

9 icranın medianı (ms) — a = 5.455, b = 10.924, c = 7.452, d = 2.454, e = 6.823

Ən yavaş sorğu **b** oldu. Bütün satışlar oxunduğundan item_id indeksi seçici filtr kimi istifadə edilmir. Tək ölçmədə vaxt fərqi sürətlənməni sübut etmir.

### Əvvəl

~~~text
╭─ Summary ───────────╮
│ Total Time: 0.0072s │
╰─────────────────────╯
╭─ Projection ──────────────────────────────────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS INTEGER), __internal_decompress_string(#2), #3, #4             │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Order By ────────────────────────────┴───────────────────────────────────────╮
│ Order By: month_start ASC, position ASC, item_id ASC                          │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS SMALLINT), __internal_compress_string_uhugeint(#2), #3, #4     │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections: #0, #1, #2, #3, #5                                               │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Filter ──────────────────────────────┴───────────────────────────────────────╮
│ Expression: position <= 3                                                     │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections: #0, #1, #2, #3, #4, #4                                           │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Window ──────────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ dense_rank() OVER (PARTITION BY month_start ORDER BY revenue DESC NULLS LAST) │
│ 3,297 rows                                                             10.0ms │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS INTEGER), __internal_decompress_string(#2), #3                 │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Hash Group By ───────────────────────┴───────────────────────────────────────╮
│ Groups: #0, #1, #2                                                            │
│ Aggregates: sum(#3)                                                           │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Projection ──────────────────────────┚┖──────────────────────────────────────╮
│ Projections: month_start, item_id, title, revenue                             │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Projection ──────────────────────────┚┖──────────────────────────────────────╮
│ Projections:                                                                  │
│ CAST(#0 AS SMALLINT), #1, __internal_compress_string_uhugeint(#2), #3         │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Hash Join ───────────────────────────┚┖──────────────────────────────────────╮
│ Join Type: INNER                                                              │
│ Conditions: event_date = day                                                  │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┰┰──────────────────────────────────────╯
                                        ┃┠─────────────────────────────────────────────────────────────────────────────────────────╮
╭─ Hash Join ───────────────────────────┚┖──────────────────────────────────────╮                                   ╭─ Table Scan ─┴──────────────╮
│ Join Type: INNER                                                              │                                   │ Table: memory.main.dim_date │
│ Conditions: item_id = item_id                                                 │                                   │ Type: Sequential Scan       │
│ 25,000 rows                                                               0µs │                                   │ Projections: day,           │
╰───────────────────────────────────────┰┰──────────────────────────────────────╯                                   │              month_start    │
                                        ┃┠────────────────────────────────────────────────────────╮                 │ Row Groups Scanned: 1 / 1   │
╭─ Table Scan ──────────────────────────┚┖──────────────────────────────────────╮  ╭─ Table Scan ─┴──────────────╮  │ 332 rows                0µs │
│ Table: memory.main.fact_ticket                                                │  │ Table: memory.main.dim_item │  ╰─────────────────────────────╯
│ Type: Sequential Scan                                                         │  │ Type: Sequential Scan       │
│ Projections: item_id, event_date, revenue                                     │  │ Projections: item_id, title │
│ Dynamic Filters:                                                              │  │ Row Groups Scanned: 1 / 1   │
│ optional: item_id IN PRF(item_id), optional: event_date IN PRF(day)           │  │ 300 rows                0µs │
│ Row Groups Scanned: 1 / 1                                                     │  ╰─────────────────────────────╯
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────────────────────────────────────────────╯

~~~

### Sonra

~~~text
╭─ Summary ───────────╮
│ Total Time: 0.0089s │
╰─────────────────────╯
╭─ Projection ──────────────────────────────────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS INTEGER), __internal_decompress_string(#2), #3, #4             │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Order By ────────────────────────────┴───────────────────────────────────────╮
│ Order By: month_start ASC, position ASC, item_id ASC                          │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS SMALLINT), __internal_compress_string_uhugeint(#2), #3, #4     │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections: #0, #1, #2, #3, #5                                               │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Filter ──────────────────────────────┴───────────────────────────────────────╮
│ Expression: position <= 3                                                     │
│ 33 rows                                                                   0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections: #0, #1, #2, #3, #4, #4                                           │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Window ──────────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ dense_rank() OVER (PARTITION BY month_start ORDER BY revenue DESC NULLS LAST) │
│ 3,297 rows                                                             20.0ms │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Projection ──────────────────────────┴───────────────────────────────────────╮
│ Projections:                                                                  │
│ #0, CAST(#1 AS INTEGER), __internal_decompress_string(#2), #3                 │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┬───────────────────────────────────────╯
╭─ Hash Group By ───────────────────────┴───────────────────────────────────────╮
│ Groups: #0, #1, #2                                                            │
│ Aggregates: sum(#3)                                                           │
│ 3,297 rows                                                                0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Projection ──────────────────────────┚┖──────────────────────────────────────╮
│ Projections: month_start, item_id, title, revenue                             │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Projection ──────────────────────────┚┖──────────────────────────────────────╮
│ Projections:                                                                  │
│ CAST(#0 AS SMALLINT), #1, __internal_compress_string_uhugeint(#2), #3         │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┒┎──────────────────────────────────────╯
╭─ Hash Join ───────────────────────────┚┖──────────────────────────────────────╮
│ Join Type: INNER                                                              │
│ Conditions: event_date = day                                                  │
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────┰┰──────────────────────────────────────╯
                                        ┃┠─────────────────────────────────────────────────────────────────────────────────────────╮
╭─ Hash Join ───────────────────────────┚┖──────────────────────────────────────╮                                   ╭─ Table Scan ─┴──────────────╮
│ Join Type: INNER                                                              │                                   │ Table: memory.main.dim_date │
│ Conditions: item_id = item_id                                                 │                                   │ Type: Sequential Scan       │
│ 25,000 rows                                                               0µs │                                   │ Projections: day,           │
╰───────────────────────────────────────┰┰──────────────────────────────────────╯                                   │              month_start    │
                                        ┃┠────────────────────────────────────────────────────────╮                 │ Row Groups Scanned: 1 / 1   │
╭─ Table Scan ──────────────────────────┚┖──────────────────────────────────────╮  ╭─ Table Scan ─┴──────────────╮  │ 332 rows                0µs │
│ Table: memory.main.fact_ticket                                                │  │ Table: memory.main.dim_item │  ╰─────────────────────────────╯
│ Type: Sequential Scan                                                         │  │ Type: Sequential Scan       │
│ Projections: item_id, event_date, revenue                                     │  │ Projections: item_id, title │
│ Dynamic Filters:                                                              │  │ Row Groups Scanned: 1 / 1   │
│ optional: item_id IN PRF(item_id), optional: event_date IN PRF(day)           │  │ 300 rows                0µs │
│ Row Groups Scanned: 1 / 1                                                     │  ╰─────────────────────────────╯
│ 25,000 rows                                                               0µs │
╰───────────────────────────────────────────────────────────────────────────────╯

~~~

## Lokal təhlükəsizlik sınağı

Eyni `X' OR '1'='1` girişi ilə birləşdirmə 2, parametrli sorğu 0 sətir qaytardı. Parametr bütün girişi filial adı kimi müqayisə edir.

## Alətlər

range ilə satış olmayan günləri də təqvimə daxil etdim. QUALIFY sıralama nəticəsini əlavə alt sorğu olmadan süzməyə imkan verdi.