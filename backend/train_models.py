"""
Standalone script to train ML models (alternative to Jupyter notebook)
Run this if you don't want to use Jupyter: python train_models.py
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import joblib

print("=" * 60)
print("AI Diabetes Detection - Model Training")
print("=" * 60)

# Load PIMA Diabetes Dataset
print("\n📥 Loading PIMA Diabetes Dataset...")
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
column_names = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome']

df = pd.read_csv(url, names=column_names)
print(f"✅ Dataset loaded! Shape: {df.shape}")

# Prepare features and target
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(f"📊 Training set: {X_train.shape[0]} samples")
print(f"📊 Testing set: {X_test.shape[0]} samples")

# Feature scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train models
print("\n🤖 Training ML Models...")

print("  1/4 Training Random Forest...")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
rf_model.fit(X_train_scaled, y_train)
rf_pred = rf_model.predict(X_test_scaled)
rf_accuracy = accuracy_score(y_test, rf_pred)
print(f"      ✅ Random Forest Accuracy: {rf_accuracy:.4f}")

print("  2/4 Training Logistic Regression...")
lr_model = LogisticRegression(random_state=42, max_iter=1000)
lr_model.fit(X_train_scaled, y_train)
lr_pred = lr_model.predict(X_test_scaled)
lr_accuracy = accuracy_score(y_test, lr_pred)
print(f"      ✅ Logistic Regression Accuracy: {lr_accuracy:.4f}")

print("  3/4 Training K-Nearest Neighbors...")
knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train_scaled, y_train)
knn_pred = knn_model.predict(X_test_scaled)
knn_accuracy = accuracy_score(y_test, knn_pred)
print(f"      ✅ KNN Accuracy: {knn_accuracy:.4f}")

print("  4/4 Training Support Vector Machine...")
svm_model = SVC(kernel='rbf', random_state=42)
svm_model.fit(X_train_scaled, y_train)
svm_pred = svm_model.predict(X_test_scaled)
svm_accuracy = accuracy_score(y_test, svm_pred)
print(f"      ✅ SVM Accuracy: {svm_accuracy:.4f}")

# Calculate metrics
models = {
    'random_forest': (rf_model, rf_pred),
    'logistic_regression': (lr_model, lr_pred),
    'knn': (knn_model, knn_pred),
    'svm': (svm_model, svm_pred)
}

metrics = {}
for name, (model, pred) in models.items():
    metrics[name] = {
        'accuracy': float(accuracy_score(y_test, pred)),
        'precision': float(precision_score(y_test, pred)),
        'recall': float(recall_score(y_test, pred)),
        'f1_score': float(f1_score(y_test, pred))
    }

# Confusion matrix
cm = confusion_matrix(y_test, rf_pred)

# Overall metrics
overall_metrics = {
    'overall_accuracy': float(np.mean([m['accuracy'] for m in metrics.values()])),
    'precision': float(np.mean([m['precision'] for m in metrics.values()])),
    'recall': float(np.mean([m['recall'] for m in metrics.values()])),
    'f1_score': float(np.mean([m['f1_score'] for m in metrics.values()])),
    'model_accuracies': {
        'random_forest': metrics['random_forest']['accuracy'],
        'logistic_regression': metrics['logistic_regression']['accuracy'],
        'knn': metrics['knn']['accuracy'],
        'svm': metrics['svm']['accuracy']
    },
    'confusion_matrix': cm.tolist(),
    'training_samples': int(X_train.shape[0]),
    'testing_samples': int(X_test.shape[0])
}

print("\n📈 Overall Performance:")
print(f"  Average Accuracy: {overall_metrics['overall_accuracy']:.4f}")
print(f"  Average Precision: {overall_metrics['precision']:.4f}")
print(f"  Average Recall: {overall_metrics['recall']:.4f}")
print(f"  Average F1 Score: {overall_metrics['f1_score']:.4f}")

# Save models
model_data = {
    'scaler': scaler,
    'random_forest': rf_model,
    'logistic_regression': lr_model,
    'knn': knn_model,
    'svm': svm_model,
    'metrics': overall_metrics,
    'feature_names': list(X.columns)
}

joblib.dump(model_data, 'model.pkl')
print("\n💾 Models saved to 'model.pkl'")
print("✅ Training complete! You can now run the FastAPI server.")
print("\nNext steps:")
print("  1. Create .env file with your GEMINI_API_KEY")
print("  2. Run: uvicorn app:app --reload --port 8000")
print("=" * 60)

