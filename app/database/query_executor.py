from app.database.connection import get_connection
from app.utils.logger import get_logger

logger = get_logger(__name__)


def execute_sql_file(file_path: str):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        with open(file_path, "r") as f:
            sql = f.read()

        cursor.execute(sql)
        conn.commit()

        logger.info(f"Executed SQL file: {file_path}")

    except Exception as e:
        conn.rollback()
        logger.error(f"SQL execution failed: {e}")
        raise

    finally:
        cursor.close()
        conn.close()
