import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    ## API Configurations
    API_BASE_URL = os.getenv("API_BASE_URL","https://api.example.com")
    API_KEY : str = os.getenv("API_KEY","")
    API_TIMEOUT : int = int(os.getenv("API_TIMEOUT",10))
    API_MAX_RETRIES : int = int(os.getenv("API_MAX_RETRIES",3))

    ## Database Configurations
    DB_HOST : str = os.getenv("DB_HOST","localhost")
    DB_PORT : int = int(os.getenv("DB_PORT",5432))
    DB_NAME : str = os.getenv("DB_NAME")
    DB_USER : str = os.getenv("DB_USER")
    DB_PASSWORD : str = os.getenv("DB_PASSWORD")

    ENVIRONMENT : str = os.getenv("ENVIRONMENT","development")
    LOG_LEVEL : str = os.getenv("LOG_LEVEL","INFO")


settings = Settings()

