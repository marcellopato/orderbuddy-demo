import asyncio
import httpx
import time
import statistics

async def benchmark_endpoint(url: str, payload: dict, iterations: int = 10):
    print(f"Benchmarking {url}...")
    latencies = []
    
    async with httpx.AsyncClient() as client:
        for i in range(iterations):
            start_time = time.perf_counter()
            try:
                response = await client.post(url, json=payload)
                end_time = time.perf_counter()
                if response.status_code < 400:
                    latencies.append((end_time - start_time) * 1000)
                else:
                    print(f"Iteration {i+1}: Error {response.status_code}")
            except Exception as e:
                print(f"Iteration {i+1}: Exception {e}")
    
    if latencies:
        print(f"\nResults for {iterations} iterations:")
        print(f"  Average Latency: {statistics.mean(latencies):.2f} ms")
        print(f"  Min Latency:     {min(latencies):.2f} ms")
        print(f"  Max Latency:     {max(latencies):.2f} ms")
        print(f"  Median Latency:  {statistics.median(latencies):.2f} ms")
    else:
        print("No successful requests recorded.")

if __name__ == "__main__":
    # Example payload based on seed data
    test_payload = {
        "originId": "6a039b1f427be66e3718300f",
        "menuId": "6a039b1f427be66e3718300e",
        "items": [
            {
                "menuItemId": "item_001",
                "quantity": 1
            }
        ],
        "paymentMethod": "card",
        "customerInfo": {
            "name": "Benchmark User",
            "phone": "555-0199"
        }
    }
    
    api_url = "http://localhost:9100/order-app/checkout"
    asyncio.run(benchmark_endpoint(api_url, test_payload))
