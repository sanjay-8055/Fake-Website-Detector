from flask import Flask, render_template, request
import pickle
import re
import socket
from urllib.parse import urlparse
from feature_extraction import extract_features

# ✅ Initialize Flask app
app = Flask(__name__)

# ✅ Load trained model
model = pickle.load(open("model.pkl", "rb"))

# 🔹 URL format validation
def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

# 🔹 Check if domain exists
def domain_exists(url):
    try:
        domain = urlparse(url).netloc
        socket.gethostbyname(domain)
        return True
    except:
        return False

# 🔹 Home route
@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        url = request.form["url"]

        # ✅ Add http if missing
        if not url.startswith("http"):
            url = "http://" + url

        # ✅ Validate URL + Domain
        if not is_valid_url(url) or not domain_exists(url):
            prediction = "Invalid or Non-existing Website ❌"
        else:
            try:
                features = extract_features(url)

                # ✅ FIX: Convert to 2D
                result = model.predict([features])[0]

                if result == 1:
                    prediction = "Fake Website ⚠️"
                else:
                    prediction = "Legitimate Website ✅"

            except Exception as e:
                prediction = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction)

# 🔹 Optional API route
@app.route("/predict", methods=["POST"])
def predict():
    url = request.form["url"]

    if not url.startswith("http"):
        url = "http://" + url

    if not is_valid_url(url) or not domain_exists(url):
        return "Invalid URL ❌"

    features = extract_features(url)
    result = model.predict([features])[0]

    return "Fake ⚠️" if result == 1 else "Legitimate ✅"

# ✅ Run the app
if __name__ == "__main__":
    app.run(debug=True)