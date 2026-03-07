import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os

RANDOM_SEED = 42

def train_regression_model():
    # 1. Load data
    data_path = "data/training_data.csv"
    if not os.path.exists(data_path):
        print(f"❌ Data file not found at {data_path}.")
        return

    df = pd.read_csv(data_path)
    X = df["title"]
    y = df["estimated_minutes"]

    # 2. Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED
    )

    # 3. Create Pipeline: TF-IDF + Random Forest Regressor
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english")),
        ("regressor", RandomForestRegressor(n_estimators=100, random_state=RANDOM_SEED))
    ])

    # 4. Train
    print("🚀 Training regression model (Random Forest) for time estimation...")
    pipeline.fit(X_train, y_train)

    # 5. Evaluate
    y_pred = pipeline.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print("\n📊 Model Evaluation:")
    print(f"Mean Absolute Error: {mae:.2f} minutes")
    print(f"R2 Score: {r2:.4f}")

    # 6. Save Model
    os.makedirs("models", exist_ok=True)
    model_path = "models/time_estimator_v1.joblib"
    joblib.dump(pipeline, model_path)
    print(f"✅ Model saved to {model_path}")

if __name__ == "__main__":
    train_regression_model()
