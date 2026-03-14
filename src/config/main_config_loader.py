import os

from dotenv import load_dotenv

load_dotenv()

def load_config():
    secret_key = os.getenv("SECRET_KEY")
    db_url = os.getenv("DATABASE_URL")
    base_url = os.getenv("BASE_URL")
    api_url = os.getenv("API_URL")
    print(f"Secret key from .env file: {secret_key}")
    print(f"DB URL from .env file: {db_url}")
    print(f"Base URL from .env file: {base_url}")
    print(f"API URL from .env file: {api_url}")


if __name__ == "__main__":
    load_config()
