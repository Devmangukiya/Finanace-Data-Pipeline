import requests
from typing import Dict,Any, Optional
from tenacity import retry,stop_after_attempt,wait_exponential
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

class APIClient:
    def __init__(self):
        self.base_url = settings.API_BASE_URL
        self.api_key = settings.API_KEY
        self.timeout = settings.API_TIMEOUT

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
        )

    @retry(stop=stop_after_attempt(3), wait = wait_exponential(multiplier=1,min=1,max=10))
    def get(self,endpoint:str,params: Optional[Dict] = None) -> Dict:
        url = f"{self.base_url}{endpoint}"
        
        logger.info(f"Calling API: {url} | params = {params}")

        response = self.session.get(url,params=params,timeout=self.timeout)

        if response.status_code == 200:
            logger.warning("Rate Limit hit. Retrying.....")
            response.raise_for_status()

        response.raise_for_status()
        return response.json()
    
    def fetch_transactions(self,start_date: str,page: int=1) -> list[Dict]:
        params = {
            "start_date": start_date,
            "page": page
        }

        data = self.get("/transactions",params=params)
        transactions = data.get("transactions",[])

        logger.info(f"Fetched {len(transactions)} transactions from page {page}")
        return transactions