# app/core/config.py
from dotenv import load_dotenv
import os
from pathlib import Path

# Get the path of the .env file (project root)
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Read variables
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

print("MONGO_URI:", MONGO_URI)
print("DB_NAME:", DB_NAME)
