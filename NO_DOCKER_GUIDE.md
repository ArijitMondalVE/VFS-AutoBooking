# VFS AutoBooking - Running Natively (No Docker, No Redis)

This guide explains how to run the entire VFS AutoBooking distributed architecture completely natively on Windows without requiring Docker or Redis. 

We have specifically refactored the system to use your existing **PostgreSQL (NeonDB)** database as both the Celery message broker and the WebSocket Pub/Sub event bus.

---

## 1. Prerequisites
- **Python 3.12+** and `uv`
- **Node.js** (for Angular)
- **PostgreSQL Database** (e.g., NeonDB)

---

## 2. Configuration (`backend/.env`)
Ensure your `backend/.env` file contains your database connection strings.

```env
# Core Database (Requires asyncpg for FastAPI)
DATABASE_URL=postgresql+asyncpg://user:password@hostname/dbname?sslmode=require&channel_binding=require

# Celery Message Broker (Requires sqla+postgresql)
CELERY_BROKER_URL=sqla+postgresql://user:password@hostname/dbname?sslmode=require

# Celery Result Backend (Requires db+postgresql)
CELERY_RESULT_BACKEND=db+postgresql://user:password@hostname/dbname?sslmode=require

SECRET_KEY=supersecretkey-for-local-dev
```

*Note: Replace `user:password@hostname/dbname` with your actual NeonDB credentials.*

---

## 3. Starting the Services

Since the backend servers run as separate processes, you need to open **three separate terminal windows**. Ensure you stop any previously running server processes before running these.

### Terminal 1: FastAPI Server
This starts the core API and the WebSocket Pub/Sub listener.
```powershell
cd backend
uv sync
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2: Celery Worker
This starts the background worker that will securely execute the Playwright browsers. 
*Note: We use the `eventlet` pool because native Celery multiprocessing has issues on Windows.*
```powershell
cd backend
uv run celery -A app.workers.celery_app worker -Q booking_queue,monitor_queue -l info -P eventlet
```
*Celery will automatically create three tables in your PostgreSQL database (`kombu_message`, `kombu_queue`, `celery_taskmeta`) to track jobs.*

### Terminal 3: Angular Frontend
This starts the UI dashboard.
```powershell
cd frontend/angular-app
npm start
```
You can now navigate to `http://localhost:4200` to view the Human-in-the-Loop dashboard.
