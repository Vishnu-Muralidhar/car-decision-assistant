# Quick Start & Run Instructions

Follow these step-by-step commands to launch, migrate, seed, and verify the application services on your local environment.

---

## 📋 Prerequisites
Ensure you have the following installed on your machine:
1. **Docker** and **Docker Compose**
2. A command terminal (PowerShell, bash, or CMD)

---

## 🛠️ Step-by-Step Launch Pipeline

### Step 1: Set Environment Variables
Create a file named `.env` inside the `backend/` folder:
`car-decision-assistant/backend/.env`
```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/car_decision_assistant
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=llama-3.1-8b-instant
LOG_LEVEL=INFO
```
*(Make sure to replace `your_groq_api_key_here` with your active Groq API Key to test real AI completions).*

Create a file named `.env` inside the `frontend/` folder:
`car-decision-assistant/frontend/.env`
```env
VITE_API_BASE_URL=http://localhost:8000
```

---

### Step 2: Build and Start Containers
From the project root folder (`car-decision-assistant/`), spin up the Docker containers:
```bash
docker compose up -d --build
```
This builds and runs:
- `car_decision_db` (Postgres database on port `5432`)
- `car_decision_backend` (FastAPI app on port `8000`)
- `car_decision_frontend` (Vite + React client on port `5173`)

---

### Step 3: Run Database Migrations
Construct the database tables inside PostgreSQL by applying Alembic migrations:
```bash
docker compose exec backend alembic upgrade head
```

---

### Step 4: Seed the Database
Populate the database with the 18 default Indian market vehicle models:
```bash
docker compose exec backend python -m app.db.seed
```
*(Expected Output: `Database seed complete. Inserted: 18, Skipped: 0`)*

---

## 🔍 Verification & Access URLs

### 1. Frontend Web Interface
Open your browser and navigate to:
👉 **[http://localhost:5173](http://localhost:5173)**
- Walk through the landing screen CTA.
- Fill out the **Decision Wizard** parameters (Budget, Fuel, transmission, and Priority sliders).
- Click **Get Shortlist Report** to view the ranked recommendation cards and structured AI narratives.
- Click **View Full Specifications** on any card to view detailed spec summaries, pros/cons, and ownership verdicts.

### 2. Interactive Swagger API Docs
To inspect endpoints schemas and test raw requests manually:
👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

### 3. Backend Health status check
Verify system status via terminal command:
```bash
curl http://localhost:8000/health
```
**Expected Response:**
```json
{"status":"healthy"}
```

---

## 🧪 Running Integration Tests
If you want to run the pipeline validation tests (which verifies filtering logic, priority weights scoring caps, determinism, and LLM fallbacks):
```bash
# Set up a local python environment
python -m venv venv
.\venv\Scripts\activate
pip install -r .\car-decision-assistant\backend\requirements.txt

# Run the integration script
python .\car-decision-assistant\.gemini\antigravity\brain\e46e641d-b9d1-4d1c-984e-8421f8be68af\scratch\verify_narrative_logic.py
```
