CREATE TABLE dim_date (
    day DATE PRIMARY KEY, month_start DATE NOT NULL,
    weekday INTEGER NOT NULL CHECK (weekday BETWEEN 1 AND 7)
);
CREATE TABLE dim_branch (branch VARCHAR PRIMARY KEY);
CREATE TABLE dim_item (
    item_id INTEGER PRIMARY KEY, title VARCHAR NOT NULL,
    category VARCHAR NOT NULL, price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
);
CREATE TABLE dim_person (
    person_sk INTEGER PRIMARY KEY, person_id INTEGER NOT NULL,
    name VARCHAR NOT NULL, branch VARCHAR NOT NULL, plan VARCHAR NOT NULL,
    valid_from DATE NOT NULL, valid_to DATE,
    UNIQUE(person_id, valid_from), CHECK(valid_to > valid_from)
);
CREATE TABLE fact_ticket (
    event_id INTEGER PRIMARY KEY,
    person_sk INTEGER NOT NULL REFERENCES dim_person(person_sk),
    item_id INTEGER NOT NULL REFERENCES dim_item(item_id),
    branch VARCHAR NOT NULL REFERENCES dim_branch(branch),
    event_date DATE NOT NULL REFERENCES dim_date(day),
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    revenue DECIMAL(12,2) NOT NULL CHECK(revenue >= 0)
);
