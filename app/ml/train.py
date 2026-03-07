import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

# Set random seed for reproducibility
RANDOM_SEED = 42

def train_baseline_model():
    # 1. Load data
    data_path = "data/training_data.csv"
    if not os.path.exists(data_path):
        print(f"❌ Data file not found at {data_path}. Run scripts/generate_data.py first.")
        return

    df = pd.read_csv(data_path)
    X = df["title"]
    y = df["category"]

    # 2. Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED, stratify=y
    )

    # 3. Create Pipeline: TF-IDF + Logistic Regression
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english")),
        ("clf", LogisticRegression(random_state=RANDOM_SEED))
    ])

    # 4. Train
    print("🚀 Training baseline model (Logistic Regression)...")
    pipeline.fit(X_train, y_train)

    # 5. Evaluate
    y_pred = pipeline.predict(X_test)
    print("\n📊 Model Evaluation:")
    print(classification_report(y_test, y_pred))

    # 6. Save Model
    os.makedirs("models", exist_ok=True)
    model_path = "models/task_category_v1.joblib"
    joblib.dump(pipeline, model_path)
    print(f"✅ Model saved to {model_path}")

if __name__ == "__main__":
    train_baseline_model()
