from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from prophet import Prophet
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files["file"]
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    df = pd.read_csv(filepath)
    if "date" not in df.columns or "amount" not in df.columns:
        return jsonify({"error": "CSV must have 'date' and 'amount' columns"}), 400
    
    df["date"] = pd.to_datetime(df["date"])
    df = df.groupby("date").sum().reset_index()
    df = df.rename(columns={"date": "ds", "amount": "y"})

    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    forecast_json = forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(30).to_dict(orient="records")
    return jsonify({"forecast": forecast_json})

@app.route("/")
def home():
    return "Finance Tracker Backend Running!"

if __name__ == "__main__":
    app.run(debug=True)