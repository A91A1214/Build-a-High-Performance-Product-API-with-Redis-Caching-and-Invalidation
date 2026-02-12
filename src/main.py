from fastapi import FastAPI
from src.api import products
from src.database import init_db
from src.config import settings
import uvicorn

app = FastAPI(
    title="High-Performance Product Catalog API",
    description="API with Redis caching for high availability and performance",
    version="1.0.0"
)

# Initialize database and seed data
@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(products.router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=settings.API_PORT)
