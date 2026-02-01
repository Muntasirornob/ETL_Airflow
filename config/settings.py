import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

LAT = float(os.getenv("LAT", 34.0522))
LON = float(os.getenv("LON", -118.2437))

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
    
DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)