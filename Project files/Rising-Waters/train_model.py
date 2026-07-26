import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

def train_and_save():
    # 1. Load Excel Dataset
    df = pd.read_excel('flood dataset.xlsx')

    # 2. Select Features matching UI inputs
    feature_cols = ['Cloud Cover', 'ANNUAL', 'Jan-Feb', 'Mar-May', 'Jun-Sep']
    X = df[feature_cols]
    y = df['flood']

    # 3. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # 4. Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 5. Model Training (Gradient Boosting / XGBoost variant)
    model = GradientBoostingClassifier(random_state=42)
    model.fit(X_train_scaled, y_train)

    # Evaluate Model
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model Training Complete! Test Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    # 6. Save Artifacts
    joblib.dump(model, 'floods.save')
    joblib.dump(scaler, 'transform.save')
    print("Artifacts successfully saved: 'floods.save' and 'transform.save'")

if __name__ == '__main__':
    train_and_save()