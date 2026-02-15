from app.database.connection import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)

PIPELINE_NAME = "finance_ingestion"


def get_last_run_timestamp():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pipeline_state (
            pipeline_name TEXT PRIMARY KEY,
            last_run_timestamp TIMESTAMP
        );
    """)

    cursor.execute("""
        SELECT last_run_timestamp
        FROM pipeline_state
        WHERE pipeline_name = %s
    """, (PIPELINE_NAME,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result and result[0]:
        return result[0].isoformat()

    # If first run
    return "2000-01-01"


def update_last_run_timestamp(timestamp):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pipeline_state (pipeline_name, last_run_timestamp)
        VALUES (%s, %s)
        ON CONFLICT (pipeline_name)
        DO UPDATE SET last_run_timestamp = EXCLUDED.last_run_timestamp
    """, (PIPELINE_NAME, timestamp))

    conn.commit()
    cursor.close()
    conn.close()

    logger.info(f"Updated last_run_timestamp to {timestamp}")
