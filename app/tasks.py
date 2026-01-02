import time
from celery import Celery
import os

# Initialize Celery with Redis connection
celery_app = Celery(
    "worker",
    broker=os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")
)

@celery_app.task(name="process_order_task")
def process_order_task(order_id: int):
    """
    Simulate heavy processing (e.g., sending confirmation email or updating logistics).
    Simulates a 5-second delay.
    """
    print(f"--- [START] Processing Order #{order_id} ---")
    time.sleep(5) 
    print(f"--- [FINISH] Order #{order_id} Processed Successfully! ---")
    return f"Order {order_id} processed"