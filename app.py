from flask import Flask, render_template, request
import pickle
from feature_extraction import extract_features

print("Starting Flask app...")

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)
        result = model.predict([features])[0]

        prediction = "Fake Website ⚠️" if result == 1 else "Legitimate Website ✅"

    return render_template("index.html", prediction=prediction)

app.run(debug=True)

if __name__ == "__main__":
    app.run(debug=True)