import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import OperationalError
DATABASE_URL = os.getenv("DATABASE_URL")


def get_engine_with_retry(retries=10, delay=3):
    for attempt in range(retries):
        try:
            engine = create_engine(DATABASE_URL)
            engine.connect()
            print("✅ Database connection established")
            return engine
        except OperationalError:
            print(f"⏳ Database not ready, retrying ({attempt + 1}/{retries})...")
            time.sleep(delay)
    raise Exception("❌ Database connection failed after retries")

engine = get_engine_with_retry()

# engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()
