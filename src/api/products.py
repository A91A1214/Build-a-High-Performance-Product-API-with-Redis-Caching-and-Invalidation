from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.database import get_db
from src.models.schema import Product, ProductCreate, ProductUpdate
from src.services.product_service import ProductService
from typing import List

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return ProductService.create_product(db, product)

@router.get("/", response_model=List[Product])
def get_products(db: Session = Depends(get_db)):
    return ProductService.get_all_products(db)

@router.get("/{id}", response_model=Product)
def get_product(id: str, db: Session = Depends(get_db)):
    product = ProductService.get_product(db, id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{id}", response_model=Product)
def update_product(id: str, product_update: ProductUpdate, db: Session = Depends(get_db)):
    product = ProductService.update_product(db, id, product_update)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(id: str, db: Session = Depends(get_db)):
    success = ProductService.delete_product(db, id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    return None
