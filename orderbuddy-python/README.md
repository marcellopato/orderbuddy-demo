# OrderBuddy Checkout API Migration (Python/FastAPI)

Technical assessment for Senior Python Engineer role. This project migrates the core Checkout API from NestJS to a high-performance FastAPI implementation.

## 🚀 Key Features
- **FastAPI Core:** Leveraging asynchronous Python for high-concurrency order processing.
- **Pydantic Validation:** Strict JSON schema enforcement for all incoming payloads.
- **Resiliency Patterns:** Implementation of **Retry with Exponential Backoff** for payment gateway integration using `tenacity`.
- **Dependency Injection:** Clean architecture using FastAPI's native DI system.
- **Database:** Non-blocking MongoDB integration using `motor`.
- **Dockerized:** Full containerization for API and MongoDB.

## 🛠 Project Structure
```text
app/
├── api/          # Route handlers
├── core/         # Config and global logic
├── db/           # Database connections (MongoDB)
├── models/       # Pydantic models (DTOs)
├── services/     # Business logic & integrations
└── main.py       # Application entry point
tests/            # Unit and Integration tests
```

## 🏃 Getting Started

### 1. Running with Docker (Recommended)
```bash
docker-compose up --build
```
Access the API at `http://localhost:8000` and documentation at `http://localhost:8000/docs`.

### 2. Seeding the Database
To test the checkout with valid data, run the seed script:
```bash
# Ensure MongoDB is running first
python seed.py
```

### 3. Running Tests
```bash
pytest
```

## 📝 Architectural Audit
Detailed answers regarding GIL, WebSockets, DI Mapping, and Task Cancellation can be found in [ARCHITECTURAL_AUDIT.md](./ARCHITECTURAL_AUDIT.md).

## 💡 Migration Decisions
- **Async Throughout:** Every layer (API -> Service -> DB) is fully asynchronous to maximize performance.
- **Schema Fidelity:** Maintained 1:1 parity with existing NestJS DTOs to ensure frontend compatibility.
- **Error Handling:** Centralized exception handling using FastAPI's HTTPExcepetions.
