import requests
from sqlalchemy.orm import Session
from models_customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all_customers():
    page = 1
    limit = 10
    all_data = []

    while True:
        res = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        data = res.json()

        all_data.extend(data["data"])

        if len(data["data"]) < limit:
            break

        page += 1

    return all_data

def upsert_customers(db: Session, customers):
    count = 0
    for c in customers:
        existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()
        if existing:
            for key, value in c.items():
                setattr(existing, key, value)
        else:
            db.add(Customer(**c))
        count += 1

    db.commit()
    return count
