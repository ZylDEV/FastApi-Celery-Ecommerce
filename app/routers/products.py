from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json
import redis
from .. import crud, schemas, database

router = APIRouter(
    prefix="/products", 
    tags=["Products"] 
)

redis_client = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)

@router.post("/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    return crud.create_product(db, product)

@router.get("/", response_model=List[schemas.Product])
def read_products(db: Session = Depends(database.get_db)):
    return crud.get_products(db)

@router.get("/{product_id}", response_model=schemas.Product)
def read_product_detail(product_id: int, db: Session = Depends(database.get_db)):
    cache_key = f"product_{product_id}"
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        return json.loads(cached_data)

    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    product_data = schemas.Product.from_orm(product).json()
    redis_client.setex(cache_key, 60, product_data)
    
    return product

@router.put("/{product_id}", response_model=schemas.Product)
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    updated_product = crud.update_product(db, product_id, product)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    redis_client.delete(f"product_{product_id}")
    return updated_product

@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(database.get_db)):
    success = crud.delete_product(db, product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    
    redis_client.delete(f"product_{product_id}")
    return {"message": "Product deleted successfully"}