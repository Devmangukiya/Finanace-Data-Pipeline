-- Create Dimension Tables

CREATE TABLE IF NOT EXISTS dim_account (
    account_id TEXT PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS dim_merchant (
    merchant_id SERIAL PRIMARY KEY,
    merchant_name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_category (
    category_id SERIAL PRIMARY KEY,
    category_name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT
);

-- Create Fact Table

CREATE TABLE IF NOT EXISTS fact_transactions (
    transaction_id TEXT PRIMARY KEY,
    account_id TEXT,
    merchant_id INT,
    category_id INT,
    date_id DATE,
    amount NUMERIC,

    FOREIGN KEY (account_id) REFERENCES dim_account(account_id),
    FOREIGN KEY (merchant_id) REFERENCES dim_merchant(merchant_id),
    FOREIGN KEY (category_id) REFERENCES dim_category(category_id),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
);
