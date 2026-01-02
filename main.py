from fastapi import FastAPI
from app import models, database
from app.routers import products, orders

# Initialize Database Tables
models.Base.metadata.create_all(bind=database.engine)

# Metadata for Swagger UI Grouping
tags_metadata = [
    {
        "name": "Products",
        "description": "Manage inventory items. Includes **Redis Caching** for high-performance reads.",
    },
    {
        "name": "Orders",
        "description": "Handle purchases with **Race Condition Protection** and **Background Processing**.",
    },
]

app = FastAPI(
    title="Distributed E-Commerce API",
    description="""
    A scalable backend API designed to handle high-concurrency product sales.
    
    ## Key Features:
    * **Anti-Race Condition:** Uses DB locking to prevent overselling.
    * **Async Workers:** Offloads heavy tasks to Celery.
    * **Caching:** Implements Cache-Aside pattern with Redis.
    """,
    version="1.0.0",
    openapi_tags=tags_metadata,
    contact={
        "name": "Backend Engineer",
        "email": "your.email@example.com",
    },
)

@app.get("/", tags=["General"])
def root():
    return {
        "message": "Distributed E-Commerce API is running!",
        "docs": "Visit /docs to view the API documentation."
    }

# Register Routers
app.include_router(products.router)
app.include_router(orders.router)