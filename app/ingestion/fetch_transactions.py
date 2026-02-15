from app.ingestion.api_client import APIClient
from app.ingestion.state_manager import (
    get_last_run_timestamp,
    update_last_run_timestamp
)
from app.database.raw_loader import insert_transactions
from app.utils.logger import get_logger

logger = get_logger(__name__)


def fetch_and_store_transactions():
    client = APIClient()
    last_run = get_last_run_timestamp()

    logger.info(f"Starting ingestion from {last_run}")

    page = 1
    all_transactions = []

    while True:
        transactions = client.fetch_transactions(start_date=last_run, page=page)

        if not transactions:
            break

        normalized = []

        for tx in transactions:
            normalized.append({
                "transaction_id": tx["transaction_id"],
                "account_id": tx["account_id"],
                "amount": tx["amount"],
                "currency": tx.get("currency", "INR"),
                "merchant": tx["merchant"],
                "category": tx["category"],
                "transaction_timestamp": tx["transaction_timestamp"],
                "source": "api"
            })

        insert_transactions(normalized)
        all_transactions.extend(normalized)

        page += 1

    if all_transactions:
        latest_timestamp = max(
            tx["transaction_timestamp"] for tx in all_transactions
        )
        update_last_run_timestamp(latest_timestamp)

    logger.info(f"Ingestion complete. Total records: {len(all_transactions)}")
