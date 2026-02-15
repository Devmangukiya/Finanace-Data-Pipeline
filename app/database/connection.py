import psycopg2
from psycopg2.extras import RealDictCursor
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

def get_connection():
    try:
        conn = psycopg2.connect(
            host = settings.DB_HOST,
            port = settings.DB_PORT,
            dbname = settings.DB_NAME,
            user = settings.DB_USER,
            password = settings.DB_PASSWORD,
            cursor_factory = RealDictCursor
        )

        return conn
    except Exception as e:
        logger.critical(f"Database connection failed: {e}")
        raise