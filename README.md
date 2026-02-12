# High-Performance Product Catalog API with Redis Caching

A production-ready RESTful API built with FastAPI, SQLAlchemy, and Redis. This project demonstrates the **Cache-Aside** strategy and effective **Cache Invalidation** to achieve high performance and data consistency.

## 🚀 Features

- **FastAPI Backend**: High-performance asynchronous API framework.
- **Redis Caching**: Implements Cache-Aside pattern for read-heavy workloads.
- **SQLAlchemy ORM**: Reliable data persistence with SQLite.
- **Dockerized**: Entire stack orchestrates via Docker Compose.
- **Robust Error Handling**: Graceful fallback to database if Redis is unavailable.
- **Automated Tests**: Integration tests verifying cache hit/miss and invalidation.

## 🛠️ Caching Strategy: Cache-Aside

The API utilizes a **Cache-Aside** strategy to minimize database load.

### Read Operations (GET)
1. Check Redis for `product:{id}`.
2. **Cache Hit**: Return data immediately.
3. **Cache Miss**: Fetch from database, store in Redis with TTL, and return.

### Write Operations (POST, PUT, DELETE)
1. Update the primary database.
2. Upon success, **invalidate (delete)** the corresponding Redis entry.

## 🚥 Setup & Running

1. **Clone & Setup**:
   ```bash
   cp .env.example .env
   docker-compose up -d --build
   ```
   API: `http://localhost:8080`

2. **Run Tests**:
   ```bash
   docker-compose exec api-service pytest tests/integration/test_api.py
   ```

## 📖 API Documentation

Swagger UI: `http://localhost:8080/docs`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/products/` | Create a new product |
| GET | `/products/{id}` | Get product details (Cached) |
| PUT | `/products/{id}` | Update product (Invalidates cache) |
| DELETE | `/products/{id}` | Delete product (Invalidates cache) |
