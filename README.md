# Distributed E-Commerce Order System 

A scalable backend API designed to handle high-concurrency product sales, ensuring data consistency (anti-race condition) and offloading heavy processing to background workers.

Built with **FastAPI**, **PostgreSQL**, **Redis**, and **Celery**, fully containerized with **Docker**.

## Features

* **Product Management (CRUD):** Create, Read, Update, and Delete products.
* **Order Processing:** Handle purchase requests securely.
* **Race Condition Handling:** Prevents overselling when multiple users buy the last item simultaneously (using Database Row Locking).
* **High Performance Caching:** Uses Redis to cache product details, reducing database load.
* **Background Tasks:** Uses Celery & Redis to handle heavy post-order processing asynchronously (simulated delay).
* **Dockerized:** One-command setup for Web, DB, Cache, and Worker.

## Tech Stack

* **Language:** Python 3.10
* **Framework:** FastAPI
* **Database:** PostgreSQL 15
* **Message Broker & Cache:** Redis
* **Task Queue:** Celery
* **Containerization:** Docker & Docker Compose

## Project Structure

```text
ecommerce_api/
├── app/
│   ├── routers/       # API Routes (Modular)
│   │   ├── products.py
│   │   └── orders.py
│   ├── crud.py        # Database logic (Create, Read, Update, Delete)
│   ├── database.py    # Database connection setup
│   ├── models.py      # SQLAlchemy database models
│   ├── schemas.py     # Pydantic models for data validation
│   └── tasks.py       # Celery background tasks
├── main.py            # API Entry point
├── docker-compose.yml # Service orchestration
├── Dockerfile         # Python image configuration
├── requirements.txt   # Python dependencies
└── README.md          # Documentation