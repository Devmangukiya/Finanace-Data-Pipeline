INSERT INTO fact_transactions (
    transaction_id,
    account_id,
    merchant_id,
    category_id,
    date_id,
    amount
)
SELECT
    r.transaction_id,
    r.account_id,
    m.merchant_id,
    c.category_id,
    DATE(r.transaction_timestamp),
    r.amount
FROM raw_transactions r
JOIN dim_merchant m
    ON r.merchant = m.merchant_name
JOIN dim_category c
    ON r.category = c.category_name
ON CONFLICT (transaction_id) DO NOTHING;
