import time
import pandas as pd
from sqlalchemy import create_engine
from pipeline import consolidate_data

from dotenv import load_dotenv
import os


load_dotenv()


DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)

SLEEP_SECONDS = 60

if __name__ == "__main__":
    while True:
        df = consolidate_data()
        df.to_sql("cotacoes", engine, if_exists="append", index=False)

        print("✅ Cotações inseridas no banco com sucesso!")

        time.sleep(SLEEP_SECONDS)
