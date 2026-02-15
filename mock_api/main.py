from fastapi import FastAPI
from datetime import datetime, timedelta
import random
import uuid

app = FastAPI()

MAX_PAGES = 2  # Stop after 2 pages

merchants = [
    ("Amazon", "Shopping"),
    ("Zomato", "Food"),
    ("Uber", "Transport"),
    ("Salary", "Income"),
    ("Rent", "Housing"),
    ("Electricity Bill", "Utilities")
]

@app.get("/transactions")
def get_transactions(start_date: str, page: int = 1):

    # Stop pagination
    if page > MAX_PAGES:
        return {"transactions": []}

    # Support full timestamp format
    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
    except ValueError:
        start_dt = datetime.fromisoformat(start_date)

    transactions = []

    for _ in range(20):
        merchant, category = random.choice(merchants)

        tx_date = start_dt + timedelta(days=random.randint(0, 30))

        transactions.append({
            "transaction_id": f"tx_{uuid.uuid4().hex[:10]}",
            "account_id": f"acc_{random.randint(1,3)}",
            "amount": round(random.uniform(-5000, 50000), 2),
            "currency": "INR",
            "merchant": merchant,
            "category": category,
            "transaction_timestamp": tx_date.strftime("%Y-%m-%d %H:%M:%S")
        })

    return {"transactions": transactions}
