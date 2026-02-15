from psycopg2.extras import execute_batch
from app.database.connection import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)


CREATE_RAW_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS raw_transactions (
    transaction_id TEXT PRIMARY KEY,
    account_id TEXT,
    amount NUMERIC,
    currency TEXT,
    merchant TEXT,
    category TEXT,
    transaction_timestamp TIMESTAMP,
    source TEXT,
    inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


INSERT_SQL = """
INSERT INTO raw_transactions (
    transaction_id,
    account_id,
    amount,
    currency,
    merchant,
    category,
    transaction_timestamp,
    source
)
VALUES (
    %(transaction_id)s,
    %(account_id)s,
    %(amount)s,
    %(currency)s,
    %(merchant)s,
    %(category)s,
    %(transaction_timestamp)s,
    %(source)s
)
ON CONFLICT (transaction_id) DO NOTHING;
"""


def insert_transactions(transactions: list):
    if not transactions:
        logger.info("No transactions to insert.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Ensure raw table exists
        cursor.execute(CREATE_RAW_TABLE_SQL)

        # Bulk insert
        execute_batch(cursor, INSERT_SQL, transactions)

        conn.commit()

        logger.info(f"Inserted {len(transactions)} transactions into raw table.")

    except Exception as e:
        conn.rollback()
        logger.error(f"Failed to insert transactions: {e}")
        raise

    finally:
        cursor.close()
        conn.close()
