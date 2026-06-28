from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This allows the browser to connect

# Load your trained model
model = joblib.load("xgboost_model.pkl")

@app.route("/analyze-risk", methods=["POST"])
def analyze_risk():
    try:
        # Get data from frontend
        data = request.get_json()
        print("📥 Received data:", data)
        
        # Convert to DataFrame (1 row)
        df = pd.DataFrame([data])
        
        # Get probability (assuming binary classification)
        prob = model.predict_proba(df)[:,1][0]
        
        print(f"📊 Fraud probability: {prob:.4f}")
        return jsonify({"fraud_probability": float(prob)})
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    print("🚀 Starting Flask server...")
    print("🌐 Open index.html in your browser")
    print("🔗 API endpoint: http://127.0.0.1:5000/analyze-risk")
    app.run(port=5000, debug=True)