-- Load Accounts
INSERT INTO dim_account (account_id)
SELECT DISTINCT account_id
FROM raw_transactions
ON CONFLICT (account_id) DO NOTHING;

-- Load Merchants
INSERT INTO dim_merchant (merchant_name)
SELECT DISTINCT merchant
FROM raw_transactions
ON CONFLICT (merchant_name) DO NOTHING;

-- Load Categories
INSERT INTO dim_category (category_name)
SELECT DISTINCT category
FROM raw_transactions
ON CONFLICT (category_name) DO NOTHING;

-- Load Dates
INSERT INTO dim_date (date_id, year, month, day)
SELECT DISTINCT
    DATE(transaction_timestamp) AS date_id,
    EXTRACT(YEAR FROM transaction_timestamp)::INT,
    EXTRACT(MONTH FROM transaction_timestamp)::INT,
    EXTRACT(DAY FROM transaction_timestamp)::INT
FROM raw_transactions
ON CONFLICT (date_id) DO NOTHING;
