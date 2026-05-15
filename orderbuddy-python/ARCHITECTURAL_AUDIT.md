# Architectural Audit - OrderBuddy Python Migration

## 1. Dependency Injection (DI) Mapping
NestJS uses a class-based, decorator-driven DI container (Constructor Injection). In FastAPI, we leverage the `Depends()` functional dependency system.
- **Service Registration:** Instead of `@Injectable()`, we define services as standard Python classes and use them as dependencies in the endpoint signatures.
- **Provider Scoping:** FastAPI dependencies are naturally "request-scoped" by default, but can be shared using the `Depends()` hierarchy.
- **Example Mapping:**
  - *NestJS:* `constructor(private readonly checkoutService: CheckoutService) {}`
  - *FastAPI:* `def endpoint(service: CheckoutService = Depends()):`

## 2. Handling the Python GIL for AI-bound Tasks
Since the assessment mentions AI/ML tasks (which are often CPU-intensive), we must bypass the Global Interpreter Lock (GIL).
- **CPU-bound tasks:** Offload to a `ProcessPoolExecutor` to run in separate system processes, allowing true parallel execution.
- **I/O-bound tasks:** Use `asyncio` for non-blocking network calls (e.g., calling an LLM API).
- **Hybrid approach:** Use Celery or RQ for long-running AI background jobs to keep the API responsive.

## 3. WebSocket Scalability
FastAPI handles WebSockets natively. For horizontal scaling (multiple instances):
- **Pub/Sub Mechanism:** Use Redis Pub/Sub to broadcast events across multiple worker nodes.
- **Session Management:** Store session data or connection states in a distributed store (Redis).
- **Sticky Sessions:** Ensure the load balancer supports sticky sessions if required by the client implementation.

## 4. Asyncio Task Cancellation for Slow AI Responses
To prevent resource exhaustion from slow AI models:
- **`asyncio.wait_for`:** Wrap AI service calls with a timeout.
- **`shield`:** Use `asyncio.shield` if a task must complete even if the client disconnects, though for cancellation, we explicitly want the timeout to raise an `asyncio.TimeoutError`.
- **Cleanup:** Implement a `try...finally` block to ensure resources are released when a task is cancelled.
