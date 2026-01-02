from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas, database, tasks
import redis

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

redis_client = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)

@router.post("/", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(database.get_db)):
    # 1. Transaction & Locking
    new_order = crud.create_order_safe(db, order)
    
    # 2. Background Task
    tasks.process_order_task.delay(new_order.id)
    
    # 3. Invalidate Cache
    redis_client.delete(f"product_{order.product_id}")
    
    return new_order