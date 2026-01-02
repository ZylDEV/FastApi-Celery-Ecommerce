from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models, schemas

# READ (GET)
def get_products(db: Session):
    return db.query(models.Product).all()

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

# CREATE (POST)
def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# UPDATE (PUT)
def update_product(db: Session, product_id: int, product_data: schemas.ProductCreate):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if db_product:
        db_product.name = product_data.name
        db_product.price = product_data.price
        db_product.stock = product_data.stock
        db.commit()
        db.refresh(db_product)
    return db_product

# DELETE (DELETE)
def delete_product(db: Session, product_id: int):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

# LOCKING (Race Condition Handler)
def create_order_safe(db: Session, order: schemas.OrderCreate):
    product = db.query(models.Product).filter(models.Product.id == order.product_id).with_for_update().first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < order.quantity:
        raise HTTPException(status_code=400, detail="Out of stock")

    product.stock -= order.quantity

    new_order = models.Order(product_id=order.product_id, quantity=order.quantity, status="processing")
    db.add(new_order)
    
    db.commit()
    db.refresh(new_order)
    
    return new_order