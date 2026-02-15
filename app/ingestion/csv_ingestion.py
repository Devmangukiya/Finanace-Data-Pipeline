import pandas as pd
from app.database.raw_loader import insert_transactions
from app.utils.logger import get_logger

logger = get_logger(__name__)


def ingest_csv(file_path: str):
    logger.info(f"Ingesting CSV file: {file_path}")

    df = pd.read_csv(file_path)

    normalized = []

    for _, row in df.iterrows():
        normalized.append({
            "transaction_id": str(row["transaction_id"]),
            "account_id": str(row["account_id"]),
            "amount": float(row["amount"]),
            "currency": row.get("currency", "INR"),
            "merchant": row["merchant"],
            "category": row["category"],
            "transaction_timestamp": row["transaction_timestamp"],
            "source": "csv"
        })

    insert_transactions(normalized)

    logger.info(f"Inserted {len(normalized)} CSV transactions")
