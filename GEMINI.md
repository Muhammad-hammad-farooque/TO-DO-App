# Mentorship: Full-Stack Agentic AI & ML Engineering

## Project: TODO-CLASS (Advanced Task Management)
An industry-grade To-Do application designed to evolve into an AI-powered task agent.

---

## 🏗️ Project Architecture
The system follows a **Three-Tier Architecture**:

1.  **Frontend (Streamlit):** The Presentation Layer. It provides a web-based UI for users to interact with their tasks. It communicates with the Backend via RESTful API calls.
2.  **Backend (FastAPI):** The Logic Layer. It handles business logic, request validation (Pydantic), and database orchestration (SQLAlchemy).
3.  **Database (PostgreSQL):** The Data Persistence Layer. It stores tasks and user information in a relational format.

### 🔄 Data Flow
`User Interface (Streamlit)` <-> `HTTP/JSON (REST API)` <-> `FastAPI Logic` <-> `SQL (SQLAlchemy)` <-> `PostgreSQL`

---

## 📂 Directory Structure
```text
D:\Todo-class\
├── app/                # Backend (FastAPI) source code
│   ├── api/            # API Route definitions (Endpoints)
│   ├── core/           # Global configuration and security settings
│   ├── crud/           # CRUD logic (Database operations)
│   ├── db/             # Database connection and SQLAlchemy models
│   ├── schemas/        # Pydantic models (Data validation/DTOs)
│   └── main.py         # Entry point for the FastAPI application
├── web/                # Frontend (Streamlit) source code
│   └── app.py          # Main Streamlit UI script
├── tests/              # Automated tests (Unit and Integration)
├── docker-compose.yml  # Multi-container orchestration (DB + API + UI)
├── requirements.txt    # Project dependencies
├── .env                # Environment secrets (DO NOT COMMIT)
└── GEMINI.md           # Project roadmap and documentation
```

---

## 🛠️ Core Components

### 1. The Database (app/db/models.py)
We use **SQLAlchemy** (an ORM) to map Python classes to SQL tables. This allows us to write Python code instead of raw SQL, making the app more maintainable and less prone to SQL injection.

### 2. The Schemas (app/schemas/task.py)
We use **Pydantic** for Data Transfer Objects (DTOs). This ensures that any data entering or leaving our API is strictly typed and validated. 
- `TaskCreate`: Fields required when making a new task.
- `Task`: Fields returned to the user (includes `id` and `timestamps`).

### 3. The CRUD (app/crud/task.py)
This is where the "heavy lifting" happens. By separating database logic into its own folder, we keep our API routes (endpoints) clean and easy to read.

---

## 🚀 Roadmap

### Phase 1: Professional Foundation ✅
1. [x] **Project Scaffolding:** Set up modular directory structure.
2. [x] **Environment Management:** Use `.env` for secrets and `requirements.txt`.
3. [x] **Database Schema:** Design normalized SQL tables for tasks.
4. [x] **API Design:** RESTful principles with FastAPI and Pydantic.

### Phase 2: Core Implementation (In-Progress)
1. [x] **CRUD Operations:** Implemented in `app/crud/task.py`.
2. [x] **Streamlit Integration:** Connected frontend to FastAPI endpoints.
3. [ ] **Containerization:** Dockerize the entire stack (Postgres + API + UI).
4. [ ] **Testing:** Add Pytest cases for API endpoints.

### Phase 3: AI Integration (Agentic AI Roadmap) 🚀
1. [ ] **Natural Language Entry:** LLM integration to parse human language into tasks.
2. [ ] **Task Prioritization:** DL model to suggest the next best action.
3. [ ] **Autonomous Agent:** A "Todo-Bot" that can reschedule tasks or send summaries.

---

## 📜 Senior Engineer's Code of Conduct
1. **Type Safety:** Always use Python type hints (`mypy` compliant).
2. **Testing:** No feature is "done" without a corresponding unit or integration test.
3. **Documentation:** Docstrings for all functions/classes.
4. **Security:** Never hardcode credentials; use environment variables.
5. **Clean Code:** Use meaningful variable names and keep functions small.
