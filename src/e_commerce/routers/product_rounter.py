from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.product import ProductResponse, ProductCreate, ProductUpdate
from ..services.product_service import product_service

product_router = APIRouter(prefix="/products", tags=["Products"])

@product_router.get("/", response_model=list[ProductResponse])
def get_all_products(db: Session = Depends(get_db)):
    return product_service.get_all_products(db)

@product_router.get("/{id}", response_model=ProductResponse)
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    return product_service.get_product_by_id(db, product_id)

@product_router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    return product_service.add_product(db, product)

@product_router.put("/{id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    return product_service.update_product(db, product_id, product)

@product_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    return product_service.delete_product(db, product_id)






