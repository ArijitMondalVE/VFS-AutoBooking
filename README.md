# VFS AutoBooking Platform

VFS AutoBooking is a sophisticated, highly scalable automation platform designed to monitor VFS Global appointment slots and book them automatically. 
It uses a robust state machine, Playwright for browser automation, PostgreSQL for state management, and Celery for distributed background processing. A real-time Angular dashboard provides Human-in-the-Loop capabilities for solving CAPTCHAs and OTPs via WebSockets.

## Architecture Highlights
- **Distributed Workers**: Uses Celery and Redis to isolate Playwright browser sessions and manage concurrency.
- **State Machine**: All booking jobs follow a strict, database-backed state machine (`DRAFT` -> `INITIALIZING` -> `NAVIGATING` -> `LOGIN_REQUIRED` -> `MONITORING`).
- **Human-in-the-Loop**: When Playwright hits a CAPTCHA or Cloudflare challenge, it suspends execution and pushes an intervention to the frontend via WebSockets. An operator can solve the CAPTCHA in the Angular UI, which triggers the worker to seamlessly resume.
- **Stealth and Resilience**: Includes browser randomization, proxy support, and exponential backoff for rate limits.

---

## Tech Stack
- **Backend**: Python 3.12, FastAPI, SQLAlchemy, Alembic, Celery
- **Database / Broker**: PostgreSQL (NeonDB compatible), Redis
- **Automation**: Playwright (Async)
- **Frontend**: Angular 17, SCSS (Glassmorphism design system)

---

## Running Locally (Development Mode)

### Prerequisites
1. **Python 3.12+** and `uv` (the ultrafast python package installer).
2. **Node.js** (for Angular).
3. **PostgreSQL** and **Redis** running natively on your machine or accessible remotely.

### 1. Backend Setup
1. Navigate to the backend directory:
   ```powershell
   cd backend
   ```
2. Create and configure your environment variables:
   Ensure `backend/.env` exists and contains your database and redis connection strings. 
   *(Note: Ensure your `DATABASE_URL` uses the `postgresql+asyncpg://` prefix.)*
   ```env
   DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/vfs_auto
   REDIS_URL=redis://localhost:6379/0
   CELERY_BROKER_URL=redis://localhost:6379/0
   CELERY_RESULT_BACKEND=redis://localhost:6379/0
   SECRET_KEY=supersecretkey-for-local-dev
   ```
3. Install dependencies:
   ```powershell
   uv pip install -r requirements.txt
   uv pip install eventlet
   ```
4. Run Database Migrations:
   ```powershell
   uv run alembic upgrade head
   ```
5. Install Playwright Browsers:
   ```powershell
   uv run playwright install chromium
   ```

### 2. Starting the Services
You will need to open three separate terminal windows:

**Terminal 1 (FastAPI Server):**
```powershell
cd backend
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 (Celery Workers):**
*Note: Windows requires the `eventlet` pool for Celery.*
```powershell
cd backend
uv run celery -A app.workers.celery_app worker -Q booking_queue,monitor_queue -l info -P eventlet
```

**Terminal 3 (Angular Frontend):**
```powershell
cd frontend/angular-app
npm install
npm start
```

You can now access the dashboard at `http://localhost:4200`.

---

## Project Structure
- `backend/app/api`: FastAPI routes (Authentication, Jobs, Interventions).
- `backend/app/automation`: The core Playwright state machine, workflows, browser managers, and intervention wait handlers.
- `backend/app/workers`: Celery tasks bridging the async web framework and the isolated Playwright browsers.
- `backend/app/models`: SQLAlchemy ORM definitions.
- `frontend/angular-app`: The UI interface for managing and monitoring automation jobs in real-time.
