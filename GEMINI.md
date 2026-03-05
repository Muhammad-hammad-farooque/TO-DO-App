# Mentorship: Full-Stack ML & DL Engineering

## Project: TODO-CLASS (Intelligent Task Management)
An industry-grade To-Do application powered by Machine Learning and Deep Learning to automate task categorization and time estimation.

---

## 🏗️ Project Architecture (Updated for ML)
The system follows a **ML-Enhanced Three-Tier Architecture**:

1.  **Frontend (Streamlit):** The Presentation Layer. Displays tasks and provides AI-powered categorizations.
2.  **Backend (FastAPI):** The Logic Layer. Orchestrates API calls and serves the ML model predictions via an internal `Inference Engine`.
3.  **Database (PostgreSQL):** The Data Persistence Layer. Stores tasks and training data (labels/features).
4.  **ML Engine (NEW):** A dedicated service for model training, evaluation, and model versioning.

---

## 📂 Directory Structure (ML-Ready)
```text
D:\Todo-class\
├── app/                # Backend (FastAPI) source code
│   ├── api/            # API Route definitions (Endpoints)
│   ├── core/           # Global configuration and security settings
│   ├── crud/           # CRUD logic (Database operations)
│   ├── db/             # Database connection and SQLAlchemy models
│   ├── schemas/        # Pydantic models (Data validation/DTOs)
│   ├── ml/             # ML Model Inference and Service Logic (NEW)
│   └── main.py         # Entry point for the FastAPI application
├── web/                # Frontend (Streamlit) source code
│   └── app.py          # Main Streamlit UI script
├── models/             # Saved model artifacts (.joblib, .pt, .onnx) (NEW)
├── notebooks/          # Jupyter Notebooks for EDA and Experimentation (NEW)
├── tests/              # Automated tests (Unit and Integration)
├── docker-compose.yml  # Multi-container orchestration (DB + API + UI)
├── requirements.txt    # Project dependencies
├── .env                # Environment secrets (DO NOT COMMIT)
└── GEMINI.md           # Project roadmap and documentation
```

---

## 🚀 ML Roadmap

### Phase 3: ML Integration (Task Categorization) 🚀
1. [ ] **Data Generation/Preparation:** Create a synthetic dataset of 1,000+ tasks for categories: `Work`, `Personal`, `Urgent`, `Shopping`.
2. [ ] **ML Modeling (Baseline):** Implement a `Scikit-learn` Pipeline with `TfidfVectorizer` and `LogisticRegression`.
3. [ ] **DL Modeling (Advanced):** Transition to a **Deep Learning** model (simple MLP or 1D-CNN) using `PyTorch`.
4. [ ] **Model Serving:** Integrate the model into the FastAPI backend so new tasks are automatically categorized on creation.
5. [ ] **Feedback Loop:** Allow users to manually correct categories, creating new training data.

### Phase 4: Regression (Time Estimation) ⏳
1. [ ] **Feature Engineering:** Extract text-based features (e.g., word count, keywords) to predict completion time.
2. [ ] **Regression Model:** Use `XGBoost` or a `Neural Network` to predict "Estimated Minutes."

---

## 📜 Senior Engineer's Code of Conduct (ML Edition)
1. **Reproducibility:** Always set a random seed for model training.
2. **Versioning:** Never overwrite model files; use versioning (e.g., `model_v1.joblib`).
3. **Validation:** Use a proper Train/Test split and report metrics (Accuracy, F1-Score).
4. **Efficiency:** Ensure model inference is fast enough for real-time API responses.
