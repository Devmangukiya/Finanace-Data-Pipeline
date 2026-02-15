import os
from app.database.query_executor import execute_sql_file
from app.utils.logger import get_logger

logger = get_logger(__name__)


BASE_DIR = os.path.dirname(__file__)


def run_transformations():
    logger.info("Starting Star Schema Transformations...")

    create_schema = os.path.join(BASE_DIR, "create_star_schema.sql")
    load_dimensions = os.path.join(BASE_DIR, "load_dimensions.sql")
    load_fact = os.path.join(BASE_DIR, "load_fact.sql")

    execute_sql_file(create_schema)
    execute_sql_file(load_dimensions)
    execute_sql_file(load_fact)

    logger.info("Star Schema Transformations Completed Successfully.")
