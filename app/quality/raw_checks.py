from app.database.connection import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)


def check_null_transaction_id():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS count
        FROM raw_transactions
        WHERE transaction_id IS NULL;
    """)

    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result["count"] > 0:
        raise ValueError("Null transaction_id found in raw data.")

    logger.info("Raw Check Passed: No null transaction_id.")


def check_null_amount():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS count
        FROM raw_transactions
        WHERE amount IS NULL;
    """)

    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result["count"] > 0:
        raise ValueError("Null amount found in raw data.")

    logger.info("Raw Check Passed: No null amount.")


def check_future_timestamps():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS count
        FROM raw_transactions
        WHERE transaction_timestamp > NOW();
    """)

    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result["count"] > 0:
        raise ValueError("Future timestamps found in raw data.")

    logger.info("Raw Check Passed: No future timestamps.")


def run_raw_checks():
    logger.info("Running Raw Data Quality Checks...")
    check_null_transaction_id()
    check_null_amount()
    check_future_timestamps()
    logger.info("All Raw Data Quality Checks Passed.")
