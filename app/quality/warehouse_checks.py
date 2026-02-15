from app.database.connection import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)


def check_fact_not_empty():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) AS count FROM fact_transactions;")
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result["count"] == 0:
        raise ValueError("Fact table is empty after transformation.")

    logger.info("Warehouse Check Passed: Fact table not empty.")


def check_orphan_merchants():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS count
        FROM fact_transactions f
        LEFT JOIN dim_merchant d
        ON f.merchant_id = d.merchant_id
        WHERE d.merchant_id IS NULL;
    """)

    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result["count"] > 0:
        raise ValueError("Orphan merchant foreign keys found.")

    logger.info("Warehouse Check Passed: No orphan merchant keys.")


def run_warehouse_checks():
    logger.info("Running Warehouse Data Quality Checks...")
    check_fact_not_empty()
    check_orphan_merchants()
    logger.info("All Warehouse Data Quality Checks Passed.")
