import sys
from app.ingestion.fetch_transactions import fetch_and_store_transactions
from app.ingestion.csv_ingestion import ingest_csv
from app.quality.raw_checks import run_raw_checks
from app.transformations.run_transformations import run_transformations
from app.quality.warehouse_checks import run_warehouse_checks
from app.utils.logger import get_logger

logger = get_logger(__name__)

def run_pipeline():
    logger.info("Starting data Pipeline.")

    try:
        
        logger.info("Step 1: Fetching API transactions")
        fetch_and_store_transactions()

        logger.info("Step 2: Runing raw data qaulity checks")
        run_raw_checks()

        logger.info("Step 3: Running star schema transformation")
        run_transformations()

        logger.info("Step 4: Running warehouse quality checks")
        run_warehouse_checks()

    except Exception as e:
        logger.critical(f"PIpeline Failed: {e}")

if __name__ == "__main__":
    run_pipeline()