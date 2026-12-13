-- Ulduz sxemi (DuckDB). Fakt cedvelinin denevarliyi: bir setir = bir ziyaret qeydi.
DROP TABLE IF EXISTS fact_visit;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_member;
DROP TABLE IF EXISTS dim_workout;
DROP TABLE IF EXISTS dim_branch;

CREATE TABLE dim_date (
    date_key   INTEGER PRIMARY KEY,
    full_date  DATE NOT NULL UNIQUE,
    year       INTEGER NOT NULL,
    month      INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    day        INTEGER NOT NULL
);

CREATE TABLE dim_member (
    member_key INTEGER PRIMARY KEY,          -- surroqat acar (her versiya ucun ayri)
    person_id  INTEGER NOT NULL,             -- tebii acar
    name       VARCHAR NOT NULL,
    branch     VARCHAR NOT NULL,
    plan       VARCHAR NOT NULL CHECK (plan IN ('standart', 'premium')),
    valid_from DATE NOT NULL,
    valid_to   DATE NOT NULL,
    is_current BOOLEAN NOT NULL,
    CHECK (valid_from <= valid_to)
);

CREATE TABLE dim_workout (
    workout_key INTEGER PRIMARY KEY,
    item_id     INTEGER NOT NULL UNIQUE,
    title       VARCHAR NOT NULL,
    category    VARCHAR NOT NULL,
    price       DECIMAL(8, 2) NOT NULL CHECK (price > 0)
);

CREATE TABLE dim_branch (
    branch_key  INTEGER PRIMARY KEY,
    branch_name VARCHAR NOT NULL UNIQUE
);

CREATE TABLE fact_visit (
    event_id    INTEGER PRIMARY KEY,
    date_key    INTEGER NOT NULL REFERENCES dim_date (date_key),
    member_key  INTEGER NOT NULL REFERENCES dim_member (member_key),
    workout_key INTEGER NOT NULL REFERENCES dim_workout (workout_key),
    branch_key  INTEGER NOT NULL REFERENCES dim_branch (branch_key),
    quantity    INTEGER NOT NULL CHECK (quantity > 0),
    amount      DECIMAL(10, 2) NOT NULL CHECK (amount >= 0)
);
