# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
import pickle
import numpy as np
import os

app = Flask(__name__)
app.secret_key = "replace_this_with_a_real_secret_in_production"

MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "rf_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")
LE_PATH = os.path.join(MODEL_DIR, "label_encoder.pkl")

# Load model artifacts
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)
with open(SCALER_PATH, "rb") as f:
    scaler = pickle.load(f)
with open(LE_PATH, "rb") as f:
    label_encoder = pickle.load(f)

FEATURE_ORDER = [
    "followers_count","following_count","posts_count","account_age_days",
    "bio_length","verified","avg_likes","avg_comments","has_url",
    "posting_frequency_per_week"
]

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", result=None)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # read inputs safely and convert
        data = []
        for feat in FEATURE_ORDER:
            val = request.form.get(feat)
            if val is None or val.strip() == "":
                # If missing, set sensible default (0) and warn — you can change behavior
                val = 0
            # convert verified/has_url to 0/1 if text 'on' etc.
            if feat in ("verified", "has_url"):
                # check for checkbox-like values
                if val.lower() in ("1", "true", "yes", "on"):
                    data.append(1)
                else:
                    try:
                        data.append(int(float(val)))
                    except:
                        data.append(0)
            else:
                # numeric conversion
                try:
                    data.append(float(val))
                except:
                    data.append(0.0)

        # Prepare array
        X = np.array([data])
        X_scaled = scaler.transform(X)
        pred_enc = model.predict(X_scaled)[0]
        pred_label = label_encoder.inverse_transform([pred_enc])[0]

        return render_template("index.html", result=pred_label, inputs=dict(zip(FEATURE_ORDER, data)))
    except Exception as e:
        # Friendly error handling; in dev show details
        flash(f"Error during prediction: {str(e)}", "danger")
        return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
