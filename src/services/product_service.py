from sqlalchemy.orm import Session
from src.models.schema import ProductDB, ProductCreate, ProductUpdate, Product
from src.services.cache_service import cache_service
from src.config import settings
from typing import Optional, List
import uuid

class ProductService:
    @staticmethod
    def get_cache_key(product_id: str) -> str:
        return f"product:{product_id}"

    @staticmethod
    def get_product(db: Session, product_id: str) -> Optional[Product]:
        cache_key = ProductService.get_cache_key(product_id)
        
        # 1. Try Cache
        cached_product = cache_service.get(cache_key)
        if cached_product:
            print(f"Cache HIT for product:{product_id}")
            return Product(**cached_product)
        
        print(f"Cache MISS for product:{product_id}")
        
        # 2. Try Database
        db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if db_product:
            product_data = Product.model_validate(db_product).model_dump()
            # 3. Store in Cache
            cache_service.set(cache_key, product_data)
            return Product(**product_data)
        
        return None

    @staticmethod
    def create_product(db: Session, product: ProductCreate) -> Product:
        db_product = ProductDB(
            id=str(uuid.uuid4()),
            **product.model_dump()
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        
        return Product.model_validate(db_product)

    @staticmethod
    def update_product(db: Session, product_id: str, product_update: ProductUpdate) -> Optional[Product]:
        db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if not db_product:
            return None
        
        update_data = product_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_product, key, value)
        
        db.commit()
        db.refresh(db_product)
        
        # Invalidate Cache
        cache_service.delete(ProductService.get_cache_key(product_id))
        
        return Product.model_validate(db_product)

    @staticmethod
    def delete_product(db: Session, product_id: str) -> bool:
        db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
        if not db_product:
            return False
        
        db.delete(db_product)
        db.commit()
        
        # Invalidate Cache
        cache_service.delete(ProductService.get_cache_key(product_id))
        
        return True

    @staticmethod
    def get_all_products(db: Session) -> List[Product]:
        # Optional: could cache list as well, but focus is on individual products
        db_products = db.query(ProductDB).all()
        return [Product.model_validate(p) for p in db_products]
