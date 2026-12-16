# Food Delivery Tracker - Day 19

## How to Run - One Command
pip install -r requirements.txt
python async_tracker.py
python orm_tracker.py

## Task 1 - AsyncIO
- asyncio.gather fetches 35000 records concurrently, non-blocking
- Writes output/async_summary.json with timing

## Task 2 - ORM SQLAlchemy
- SQLAlchemy ORM, Order table, migrations via create_all
- Handles 35000 records, relationships ready
- Writes output/orm_summary.json

## Trade-offs
- Async good for IO tasks, not CPU tasks
- ORM easy but raw SQL faster for huge data

## Security Check
- No passwords in code, SQLite local DB only
