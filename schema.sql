CREATE DATABASE phonepe;
USE phonepe;

-- =========================
-- AGGREGATED TABLES
-- =========================

CREATE TABLE aggregated_transaction (
    state VARCHAR(100),
    year INT,
    quarter INT,
    transaction_type VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);

CREATE TABLE aggregated_user (
    state VARCHAR(100),
    year INT,
    quarter INT,
    brand VARCHAR(100),
    count BIGINT,
    percentage FLOAT
);

CREATE TABLE aggregated_insurance (
    state VARCHAR(100),
    year INT,
    quarter INT,
    insurance_type VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);

-- =========================
-- MAP TABLES
-- =========================

CREATE TABLE map_transaction (
    state VARCHAR(100),
    year INT,
    quarter INT,
    district VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);

CREATE TABLE map_user (
    state VARCHAR(100),
    year INT,
    quarter INT,
    district VARCHAR(100),
    registered_users BIGINT,
    app_opens BIGINT
);

CREATE TABLE map_insurance (
    state VARCHAR(100),
    year INT,
    quarter INT,
    district VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);

-- =========================
-- TOP TABLES
-- =========================

CREATE TABLE top_transaction (
    state VARCHAR(100),
    year INT,
    quarter INT,
    entity_name VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);

CREATE TABLE top_user (
    state VARCHAR(100),
    year INT,
    quarter INT,
    entity_name VARCHAR(100),
    registered_users BIGINT
);

CREATE TABLE top_insurance (
    state VARCHAR(100),
    year INT,
    quarter INT,
    entity_name VARCHAR(100),
    count BIGINT,
    amount DOUBLE
);