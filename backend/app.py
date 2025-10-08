from flask import Flask, request, jsonify
import pickle
import pandas as pd
from flask_cors import CORS  # allow frontend to access backend

app = Flask(__name__)
CORS(app)  # enable cross-origin requests

# Load trained model
with open('linear_model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/predict', methods=['POST'])
def predict():
    # Get data sent from frontend
    data = request.get_json()
    
    # Convert to DataFrame for the model
    df = pd.DataFrame([data])
    
    # Make prediction
    prediction = model.predict(df)[0]
    
    # Send prediction back as JSON
    return jsonify({'predicted_aqi': round(prediction, 2)})

if __name__ == '__main__':
    app.run(debug=True)
