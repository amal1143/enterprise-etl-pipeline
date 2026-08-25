-- Warehouse table loaded by the SQLAlchemy ETL pipeline (etl/load/postgres_loader.py).
-- This is a separate, ETL-owned table -- it is NOT managed by Django migrations,
-- since it belongs to the data warehouse layer, not the Django app.
-- postgres_loader.py also creates this automatically at pipeline startup
-- (CREATE TABLE IF NOT EXISTS), so running this file by hand is optional.

CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(255) PRIMARY KEY,
    source VARCHAR(50) NOT NULL,
    name VARCHAR(255),
    email VARCHAR(255),
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
