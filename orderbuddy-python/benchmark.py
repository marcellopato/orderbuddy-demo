import asyncio
import httpx
import time
import statistics

async def benchmark_endpoint(name: str, url: str, payload: dict, iterations: int = 10):
    print(f"\nBenchmarking {name} ({url})...")
    latencies = []
    
    async with httpx.AsyncClient() as client:
        # Warmup
        try:
            await client.post(url, json=payload)
        except:
            pass
            
        for i in range(iterations):
            start_time = time.perf_counter()
            try:
                response = await client.post(url, json=payload, timeout=30.0)
                end_time = time.perf_counter()
                if response.status_code < 400:
                    latencies.append((end_time - start_time) * 1000)
                else:
                    print(f"Iteration {i+1}: Error {response.status_code} - {response.text}")
            except Exception as e:
                print(f"Iteration {i+1}: Exception {e}")
    
    if latencies:
        avg = statistics.mean(latencies)
        p50 = statistics.median(latencies)
        p95 = sorted(latencies)[int(len(latencies) * 0.95)] if len(latencies) >= 20 else max(latencies)
        
        print(f"Results for {len(latencies)}/{iterations} successful iterations:")
        print(f"  Average Latency: {avg:.2f} ms")
        print(f"  Min Latency:     {min(latencies):.2f} ms")
        print(f"  Max Latency:     {max(latencies):.2f} ms")
        print(f"  Median (P50):    {p50:.2f} ms")
        return {"name": name, "avg": avg, "min": min(latencies), "max": max(latencies), "p50": p50}
    else:
        print("No successful requests recorded.")
        return None

async def main():
    # IDs from seed.py
    # Restaurant ID: rest_123
    # Location ID:   6a07603397f2b1c93a1689c2
    # Menu ID:       6a07603397f2b1c93a1689c3
    # Origin ID:     6a07603397f2b1c93a1689c4
    
    test_payload = {
        "originId": "6a07603397f2b1c93a1689c4",
        "menuId": "6a07603397f2b1c93a1689c3",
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
    
    iterations = 20
    nestjs_url = "http://localhost:8002/order-app/checkout"
    python_url = "http://localhost:9100/order-app/checkout"
    
    results = []
    res_nest = await benchmark_endpoint("NestJS (Node.js)", nestjs_url, test_payload, iterations)
    res_py = await benchmark_endpoint("FastAPI (Python)", python_url, test_payload, iterations)
    
    if res_nest and res_py:
        improvement = (res_nest['avg'] - res_py['avg']) / res_nest['avg'] * 100
        print(f"\nSummary:")
        print(f"  NestJS Avg: {res_nest['avg']:.2f} ms")
        print(f"  Python Avg: {res_py['avg']:.2f} ms")
        print(f"  Performance Gain: {improvement:.2f}%")

if __name__ == "__main__":
    asyncio.run(main())
