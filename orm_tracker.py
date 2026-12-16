import time, json
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    city = Column(String(50))
    amount = Column(Float)
    delivery_time = Column(Integer)
    status = Column(String(20))

# Database Setup - settings outside code concept
engine = create_engine('sqlite:///food_delivery.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

def main():
    start = time.time()
    # Input Check
    if session.query(Order).count() == 0:
        # Insert 35,000 records
        import random
        cities = ['Hyderabad','Bangalore','Chennai','Mumbai']
        bulk = []
        for i in range(35000):
            bulk.append(Order(city=random.choice(cities), amount=random.randint(100,2000), delivery_time=random.randint(15,70), status='delivered'))
            if len(bulk) >= 1000:
                session.bulk_save_objects(bulk)
                session.commit()
                bulk = []
        if bulk:
            session.bulk_save_objects(bulk)
            session.commit()

    total = session.query(Order).count()
    late = session.query(Order).filter(Order.delivery_time > 45).count()
    summary = {
        "total_records": total,
        "late_deliveries": late,
        "late_percentage": round(late/total*100,2) if total else 0,
        "processing_time_seconds": round(time.time()-start, 2)
    }
    print(summary)
    with open("output/orm_summary.json","w") as f:
        json.dump(summary, f, indent=2)

if __name__ == "__main__":
    main()
