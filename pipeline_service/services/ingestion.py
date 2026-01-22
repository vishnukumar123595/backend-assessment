import requests
from sqlalchemy.dialects.postgresql import insert
from database import SessionLocal
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_customers():
    session = SessionLocal()
    page = 1
    limit = 10
    total_processed = 0

    try:
        while True:
            response = requests.get(FLASK_URL, params={"page": page, "limit": limit}, timeout=5)
            response.raise_for_status()
            payload = response.json()

            customers = payload.get("data", [])
            if not customers:
                break

            for customer in customers:
                stmt = insert(Customer).values(**customer)
                stmt = stmt.on_conflict_do_update(
                    index_elements=["customer_id"],
                    set_=customer
                )
                session.execute(stmt)
                total_processed += 1

            session.commit()
            page += 1

    except Exception:
        session.rollback()
        raise
    finally:
        session.close()     
    return total_processed
