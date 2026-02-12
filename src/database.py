from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.config import settings
from src.models.schema import Base, ProductDB
import uuid

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Seed if empty
        if db.query(ProductDB).count() == 0:
            sample_products = [
                ProductDB(
                    id=str(uuid.uuid4()),
                    name="Wireless Mouse",
                    description="Ergonomic wireless mouse with 2.4GHz connection",
                    price=25.99,
                    stock_quantity=150
                ),
                ProductDB(
                    id=str(uuid.uuid4()),
                    name="Mechanical Keyboard",
                    description="RGB backlit mechanical keyboard with blue switches",
                    price=89.99,
                    stock_quantity=50
                ),
                ProductDB(
                    id=str(uuid.uuid4()),
                    name="Gaming Monitor",
                    description="27-inch 144Hz 1ms response time gaming monitor",
                    price=299.99,
                    stock_quantity=30
                ),
                ProductDB(
                    id=str(uuid.uuid4()),
                    name="USB-C Hub",
                    description="7-in-1 USB-C hub with HDMI, PD, and USB 3.0",
                    price=45.50,
                    stock_quantity=200
                ),
                ProductDB(
                    id=str(uuid.uuid4()),
                    name="Noise Cancelling Headphones",
                    description="Over-ear noise cancelling wireless headphones",
                    price=199.99,
                    stock_quantity=75
                )
            ]
            db.add_all(sample_products)
            db.commit()
            print("Database seeded with initial products.")
    finally:
        db.close()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
