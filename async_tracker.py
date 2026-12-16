import asyncio, time, json
from pathlib import Path

async def fetch_api_resource(resource_id):
    # Non-blocking IO - Simulating API fetch
    await asyncio.sleep(0.001)
    return {"order_id": resource_id, "city": "Hyderabad", "amount": 500, "delivery_time": 30}

async def main():
    start = time.time()
    # 35,000 records - Concurrent Fetch
    tasks = [fetch_api_resource(i) for i in range(35000)]
    results = await asyncio.gather(*tasks)
    summary = {
        "total_records": len(results),
        "late_deliveries": sum(1 for r in results if r["delivery_time"] > 45),
        "processing_time_seconds": round(time.time()-start, 2),
        "method": "asyncio gather - concurrent"
    }
    Path("output").mkdir(exist_ok=True)
    with open("output/async_summary.json","w") as f:
        json.dump(summary, f, indent=2)
    print(summary)

if __name__ == "__main__":
    asyncio.run(main())
