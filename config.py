import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Database Configuration
class Config:
    DB_HOST = os.getenv("DB_HOST")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_USER = os.getenv("DB_USER")
    DB_NAME = os.getenv("DB_NAME")

    # Other configurations (if needed)
    DEBUG = True
