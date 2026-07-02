# AI-Powered Car Decision Assistant — Production MVP

This repository contains the complete implementation of the **AI-Powered Car Decision Assistant**. This system combines a deterministic, mathematical scoring recommendation engine with structured explanations generated concurrently by Groq LLM (with robust local rule-based fallback).

---

## 📋 Evaluation & Core Decisions

### 1. What did you build and why? What did you deliberately cut?
* **What was built**: We built a complete multi-tier web application consisting of a React frontend, a FastAPI backend with PostgreSQL persistence, and a deterministic scoring engine integrated with the Groq API. We built it to demonstrate how a consumer-facing product can harness AI to summarize and explain vehicle specifications while guaranteeing 100% predictable, reproducible recommendation rankings that are completely separated from the LLM.
* **What was deliberately cut**:
  - *No Global State Libraries*: We deliberately cut global state engines (Redux, Zustand, React Query) on the frontend to keep the React bundle lightweight and easily runnable on 8GB host environments.
  - *No Heavy Charting Libraries*: Visual progress indicators are custom built using pure Tailwind CSS utility components, preventing bloated dependency structures.
  - *No Complex LLM Agents*: We cut heuristic/agentic loops, maintaining a strict linear pipeline: SQL filter ➔ In-Memory Scoring ➔ Concurrent LLM completion ➔ UI Hydration.

### 2. What’s your tech stack and why did you pick it?
* **Frontend**: React (Vite) + Tailwind CSS v3 + React Hook Form + Zod.
  - *Why*: React is the industry standard for componentized UI; Vite provides instant hot-reloading; Tailwind allows rich, custom styling without heavy overhead; React Hook Form + Zod ensures strict schema verification on the client before network requests.
* **Backend**: FastAPI + SQLAlchemy 2.0 (via `asyncpg` driver) + Alembic.
  - *Why*: FastAPI is extremely lightweight, uses asyncio for high concurrency, and auto-generates Swagger schemas; SQLAlchemy 2.0 provides type-safe ORM definitions; Alembic ensures robust schema migrations.
* **Database**: PostgreSQL 16.
  - *Why*: PostgreSQL is a highly robust, production-grade relational database with native support for indexing and complex queries.
* **AI Integration**: Groq API (`llama-3.1-8b-instant`).
  - *Why*: Groq offers sub-second inference latencies and is fully OpenAI-compatible.

### 3. What did you delegate to AI tools vs. do manually?
* **What was delegated to AI tools**:
  - *Component Boilerplates*: Creating the basic skeletons for form inputs, range sliders, progress bars, and header/footer layouts.
  - *Database Seed Extraction*: Extracting the 18 vehicle specifications from the CSV rows and writing the initial mapping seeder.
  - *Mock Integration Verification*: Generating test simulation scripts in the scratch directory.
* **What was done manually**:
  - *Priority Normalization Math*: Designing and adjusting the scaling formula ($M_c = 65 \times \frac{B_c \times P_c}{\sum B_k \times P_k}$) to distribute weights dynamically across user priority sliders.
  - *Asyncio Concurrency & Timeouts*: Writing the concurrent task execution engine with `asyncio.gather` and wrapping completions in `asyncio.wait_for` timeout blocks.
  - *Validation and Local Fallbacks*: Crafting the regular expressions to reject responses containing markdown symbols and building the rule-based local fallback text engine.
* **Where the tools helped most**: Writing standard boilerplate components and FastAPI schema models. They dramatically sped up UI styling iterations.
* **Where they got in the way**: AI models occasionally attempted to introduce generic helper libraries or import files that did not exist, requiring manual correction of imports and module scopes.

### 4. If you had another 4 hours, what would you add?
* **Async API Explanation Fetching**: Instead of making the POST `/api/recommend` block and wait for AI completion (even if concurrent), we would immediately return the recommendation list and have the frontend fetch each card's AI explanation asynchronously. This would load the recommendations screen instantly (< 50ms) and hydrate explanations in the background.
* **Comprehensive Integration Tests**: Adding unit and end-to-end integration tests using `pytest-asyncio` and `playwright`.
* **Database Pagination & Search**: Exposing full pagination headers and textual search queries for the main Car Specifications lists on the backend.

---

## 📁 Directory Structure
```text
car-decision-assistant/
├── backend/
│   ├── app/
│   │   ├── api/                  # CRUD and recommendation routes
│   │   ├── core/                 # Config & logging setups
│   │   ├── db/                   # Async session generator and seeding scripts
│   │   ├── llm/                  # Base & Groq LLM Clients (Scaffolded)
│   │   ├── models/               # SQLAlchemy Models
│   │   ├── repositories/         # Car repository persistence layer
│   │   ├── schemas/              # Pydantic schemas
│   │   ├── services/             # Recommendation, Scoring, Narrative services
│   │   └── main.py               # Application startup entry point
│   ├── alembic/                  # Database migration scripts
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── alembic.ini
│   ├── Dockerfile
│   └── requirements.txt
├── database/
│   └── cars.csv                  # Indian market dataset
├── frontend/
│   ├── src/
│   │   ├── components/           # Reusable wizard & recommendation layouts
│   │   ├── hooks/                # Custom API hooks
│   │   ├── pages/                # Home, Wizard, Results, Details, NotFound
│   │   ├── services/             # API Axios interfaces
│   │   ├── utils/                # Currency formatters
│   │   ├── App.jsx               # Route mappings and core layout
│   │   ├── index.css             # Tailwind imports & baseline typography
│   │   └── main.jsx              # React mounting entrypoint
│   ├── Dockerfile
│   ├── package.json
│   ├── postcss.config.js
│   ├── tailwind.config.js
│   └── vite.config.js
├── docker-compose.yml
└── README.md
```

---

## 🛠️ Setup & Running Instructions

### 1. Configure Respective Environment Files
Create `backend/.env`:
```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/car_decision_assistant
LLM_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=llama-3.1-8b-instant
LOG_LEVEL=INFO
```

Create `frontend/.env`:
```env
VITE_API_BASE_URL=http://localhost:8000
```

### 2. Launch Services
Run the following command from the `car-decision-assistant/` root folder:
```bash
docker compose up -d --build
```

### 3. Run Database Migrations & Seeding
Apply Alembic schemas:
```bash
docker compose exec backend alembic upgrade head
```
Seed the 18 vehicle records:
```bash
docker compose exec backend python -m app.db.seed
```

### 4. Verify API Health Status
```bash
curl http://localhost:8000/health
```
**Expected Response:**
```json
{"status":"healthy"}
```

Navigate to `http://localhost:5173` to access the application UI.
