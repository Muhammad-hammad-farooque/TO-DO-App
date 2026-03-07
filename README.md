# 📝 TODO-CLASS: Intelligent Task Management

**TODO-CLASS** is an industry-grade task management application powered by Machine Learning. It goes beyond a simple list by automatically categorizing your tasks and estimating completion time using an internal Inference Engine.

---

## 🏗️ Architecture (ML-Enhanced Three-Tier)

1.  **Frontend (Streamlit):** Interactive UI for task entry and visualization.
2.  **Backend (FastAPI):** High-performance API orchestrating business logic and ML inference.
3.  **Database (PostgreSQL):** Persistent storage for tasks and AI-generated metadata.
4.  **ML Engine:** 
    *   **Classifier:** TF-IDF + Logistic Regression for task categorization (Work, Personal, Urgent, Shopping).
    *   **Regressor:** Random Forest for predicting "Estimated Minutes" to completion.

---

## 🛠️ Tech Stack

- **Backend:** FastAPI, SQLAlchemy, Pydantic, PostgreSQL
- **Frontend:** Streamlit, Requests, Pandas
- **Machine Learning:** Scikit-learn, Joblib, NumPy
- **DevOps:** Docker, Docker Compose, Python-dotenv

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- PostgreSQL (or use Docker)
- Virtual Environment (`venv`)

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/todo-class.git
cd todo-class

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Data Generation & Model Training
Before running the app, you must generate synthetic data and train the baseline models:
```bash
# Generate 1,000 synthetic samples
python scripts/generate_data.py

# Train Classification Model (Categorization)
python app/ml/train.py

# Train Regression Model (Time Estimation)
python app/ml/train_regression.py
```

### 4. Running the Application
Create a `.env` file based on `.env.example`, then start the services:

**Start the Backend:**
```bash
uvicorn app.main:app --reload
```

**Start the Frontend:**
```bash
streamlit run web/app.py
```

---

## 📂 Project Structure
- `app/api/`: FastAPI route definitions.
- `app/ml/`: ML service logic and training scripts.
- `app/db/`: Database models and connection settings.
- `models/`: Saved model artifacts (.joblib).
- `web/`: Streamlit frontend source code.
- `scripts/`: Data generation and utility scripts.

---

## 📜 Roadmap
- [x] Phase 1: Basic CRUD API & UI
- [x] Phase 2: Database Persistence (PostgreSQL)
- [x] Phase 3: Baseline ML (Categorization)
- [x] Phase 4: Regression Model (Time Estimation)
