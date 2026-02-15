from app.quality.raw_checks import run_raw_checks
from app.quality.warehouse_checks import run_warehouse_checks
from app.utils.logger import get_logger

logger = get_logger(__name__)


def run_all_validations():
    logger.info("Starting Full Data Validation Process...")

    run_raw_checks()
    run_warehouse_checks()

    logger.info("All Data Quality Checks Completed Successfully.")
