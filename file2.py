from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

print(" Looking for model file...")


model_path = "xgboost_model.pkl"

if not os.path.exists(model_path):
    print(f" ERROR: Model file not found at: {model_path}")
    print(f" Current directory: {os.getcwd()}")
    print("Please run file1.py first to create the model.")
    print("Make sure both files are in the same folder.")
    exit(1)

try:
    model = joblib.load(model_path)
    print(f" Model loaded from: {model_path}")
    
   
    if hasattr(model, 'feature_names_in_'):
        print(f" Model expects {len(model.feature_names_in_)} features:")
        for i, feature in enumerate(model.feature_names_in_, 1):
            print(f"  {i}. {feature}")
    else:
        print(" Warning: Model doesn't have feature_names_in_ attribute")
        
except Exception as e:
    print(f" Error loading model: {str(e)}")
    exit(1)

@app.route("/analyze-risk", methods=["POST"])
def analyze_risk():
    try:
        
        data = request.get_json()
        print(f"\n Received request with data:")
        for key, value in data.items():
            print(f"  {key}: {value}")
        
        
        df = pd.DataFrame([data])
        
        
        if hasattr(model, 'feature_names_in_'):
            df = df[model.feature_names_in_]
        
       
        prob = model.predict_proba(df)[:,1][0]
        
        print(f" Fraud probability: {prob:.4f} ({prob*100:.2f}%)")
        
      
        risk_level = "HIGH RISK " if prob > 0.5 else "LOW RISK "
        
        return jsonify({
            "fraud_probability": float(prob),
            "risk_level": risk_level,
            "message": f"Fraud probability is {prob*100:.2f}%"
        })
        
    except Exception as e:
        print(f" Error in prediction: {str(e)}")
        return jsonify({
            "error": str(e),
            "message": "Please check your input data format"
        }), 400

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": True,
        "model_type": "XGBoost",
        "endpoints": {
            "health": "GET /health",
            "predict": "POST /analyze-risk"
        }
    })

@app.route("/features", methods=["GET"])
def features():
    """Get the features the model expects"""
    if hasattr(model, 'feature_names_in_'):
        return jsonify({
            "features": list(model.feature_names_in_),
            "count": len(model.feature_names_in_)
        })
    else:
        return jsonify({
            "features": ["distance_from_home", "distance_from_last_transaction", 
                        "ratio_to_median_purchase_price", "repeat_retailer", 
                        "used_chip", "used_pin_number", "online_order"],
            "note": "Default features based on dataset"
        })

if __name__ == "__main__":
    print("\n" + "="*50)
    print(" FRAUD DETECTION API STARTING")
    print("="*50)
    print(f" Model: {model_path}")
    print(f" Health check: http://127.0.0.1:5000/health")
    print(f" Get features: http://127.0.0.1:5000/features")
    print(f" Predict endpoint: http://127.0.0.1:5000/analyze-risk")
    print(f" Method: POST with JSON data")
    print("="*50)
    print(" Open index.html in browser to test")
    print("="*50 + "\n")
    
    app.run(host="127.0.0.1", port=5001, debug=True)