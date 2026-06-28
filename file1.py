
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings
import os
import joblib

warnings.filterwarnings("ignore")

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

print("=" * 60)
print("STARTING FRAUD DETECTION MODEL TRAINING")
print("=" * 60)

# Load data
data = "card_transdata.csv"  
print(f"📂 Loading data from: {data}")
df = pd.read_csv(data)
print(f"✅ Data loaded. Shape: {df.shape}")
print(f"\n📊 First few rows:")
print(df.head())
print(f"\n🎯 Fraud distribution:")
print(df['fraud'].value_counts()) 

# Prepare features
X = df.drop("fraud", axis=1)
y = df["fraud"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=10)
print(f"\n📐 Train shape: {X_train.shape}, Test shape: {X_test.shape}")

# Scale data (optional for XGBoost but keeping your code)
scaler = StandardScaler()
XTT = scaler.fit_transform(X_train)
XTT_test = scaler.transform(X_test)

print("\n" + "=" * 60)
print("TRAINING XGBOOST MODEL")
print("=" * 60)

# Train XGBoost model
xgb_model = XGBClassifier(
    n_estimators=10, 
    scale_pos_weight=6,
    use_label_encoder=False,
    eval_metric='logloss',
    random_state=42
)

xgb_model.fit(X_train, y_train)

# Make predictions
y_train_xgb = xgb_model.predict(X_train)
y_prob_train_xgb = xgb_model.predict_proba(X_train)[:,1]
y_pred_xgb = xgb_model.predict(X_test)
y_prob_xgb = xgb_model.predict_proba(X_test)[:,1]

# Evaluate
print("\n📈 XGBoost - TRAIN Results:")
print("Classification Report:")
print(classification_report(y_train, y_train_xgb))
print(f"ROC-AUC Score: {roc_auc_score(y_train, y_prob_train_xgb):.4f}")

print("\n📊 XGBoost - TEST Results:")
print("Classification Report:")
print(classification_report(y_test, y_pred_xgb))
print(f"ROC-AUC Score: {roc_auc_score(y_test, y_prob_xgb):.4f}")

print("\n" + "=" * 60)
print("SAVING THE MODEL")
print("=" * 60)

# Save the model with full path
current_dir = os.getcwd()
model_filename = "xgboost_model.pkl"
model_path = os.path.join(current_dir, model_filename)

print(f"📁 Current directory: {current_dir}")
print(f"💾 Saving model to: {model_path}")

joblib.dump(xgb_model, model_path)

# Verify the model was saved
if os.path.exists(model_path):
    file_size = os.path.getsize(model_path) / 1024  # Convert to KB
    print(f"✅ Model saved successfully!")
    print(f"📦 File size: {file_size:.2f} KB")
    
    # Print the features the model expects
    print(f"\n🔧 Model expects these {len(X.columns)} features:")
    for i, feature in enumerate(X.columns, 1):
        print(f"  {i}. {feature}")
    
    print("\n🎉 Training complete! Model is ready for Flask app.")
else:
    print("❌ ERROR: Model file was not created!")

print("\n" + "=" * 60)
print("NEXT STEPS:")
print("=" * 60)
print("1. Make sure 'card_transdata.csv' is in the same folder")
print("2. Run 'python file1.py' to train and save the model")
print("3. Then run 'python file2.py' to start the Flask server")
print("4. Open index.html in your browser to test")
print("=" * 60)