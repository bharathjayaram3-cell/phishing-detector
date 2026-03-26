from flask import Flask, request, render_template
import pickle
from utils.feature_extraction import extract_features

app = Flask(__name__)

import os
import pickle

# Get the directory where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model", "phishing_model.pkl")

model = pickle.load(open(model_path, "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        url = request.form["url"]
        features = [0]*30
        result = model.predict([features])[0]

        prediction = "Phishing" if result == 1 else "Safe"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", 
    port=int(os.environ.get("PORT", 10000)))