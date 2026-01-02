from pydantic import BaseModel

# Schema Produk
class ProductBase(BaseModel):
    name: str
    price: float
    stock: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    class Config:
        orm_mode = True

# Schema Order
class OrderCreate(BaseModel):
    product_id: int
    quantity: int

class Order(OrderCreate):
    id: int
    status: str
    class Config:
        orm_mode = True