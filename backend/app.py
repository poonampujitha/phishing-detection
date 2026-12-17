
from flask import Flask, request, render_template, jsonify
from flask_cors import CORS
import numpy as np
import pickle
import re
import ipaddress
from urllib.parse import urlparse
import warnings

from feature import FeatureExtraction

warnings.filterwarnings("ignore")

app = Flask(__name__)
CORS(app)

# Load trained model
with open("pickle/model.pkl", "rb") as file:
    gbc = pickle.load(file)


# ---------------- URL VALIDATION ----------------

def validate_url(value):
    value = value.strip()

    if not value:
        return False, "Please enter a URL."

    # Add HTTPS if scheme is missing
    if "://" not in value:
        value = "https://" + value

    try:
        parsed = urlparse(value)

        if parsed.scheme not in ("http", "https"):
            return False, "Only HTTP and HTTPS URLs are accepted."

        host = parsed.hostname

        if not host:
            return False, "Invalid URL. Please enter a valid website address."

        # Validate port if supplied
        try:
            parsed.port
        except ValueError:
            return False, "Invalid port number."

        # Validate IP address
        try:
            ipaddress.ip_address(host)
            return True, value
        except ValueError:
            pass

        # Validate domain
        if "." not in host or len(host) > 253:
            return False, "Invalid URL. Enter a valid domain such as example.com."

        labels = host.split(".")

        for label in labels:
            if not re.fullmatch(
                r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?",
                label
            ):
                return False, "Invalid domain name."

        if len(labels[-1]) < 2:
            return False, "Invalid domain extension."

        return True, value

    except Exception:
        return False, "Invalid URL. Please check your input."


# ---------------- MODEL PREDICTION ----------------

def predict_url(url):
    obj = FeatureExtraction(url)

    features = obj.getFeaturesList()

    if len(features) != 30:
        raise ValueError(
            f"Expected 30 features, but received {len(features)}"
        )

    x = np.array(features).reshape(1, 30)

    prediction = int(gbc.predict(x)[0])
    probabilities = gbc.predict_proba(x)[0]

    # Dataset classes are expected to be [-1, 1]
    classes = list(gbc.classes_)

    phishing_index = classes.index(-1)
    safe_index = classes.index(1)

    phishing_probability = float(probabilities[phishing_index])
    safe_probability = float(probabilities[safe_index])

    return {
        "prediction": prediction,
        "probability_safe": round(safe_probability, 4),
        "probability_phishing": round(phishing_probability, 4)
    }


# ---------------- HOME PAGE ----------------

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        url = request.form.get("url", "")

        valid, result = validate_url(url)

        if not valid:
            return render_template(
                "index.html",
                xx=-1,
                url=url,
                error=result
            )

        url = result

        try:
            result_data = predict_url(url)

            return render_template(
                "index.html",
                xx=result_data["probability_safe"],
                url=url,
                prediction=result_data["prediction"],
                phishing_probability=result_data["probability_phishing"],
                safe_probability=result_data["probability_safe"],
                error=None
            )

        except Exception as e:
            app.logger.exception("URL analysis failed")

            return render_template(
                "index.html",
                xx=-1,
                url=url,
                error="Unable to analyze this website. Please try another URL."
            )

    return render_template(
        "index.html",
        xx=-1,
        url="",
        error=None
    )


# ---------------- REST API ----------------

@app.route("/api/check_url", methods=["POST"])
def check_url():

    data = request.get_json(silent=True) or {}

    url = data.get("url", "")

    if not isinstance(url, str):
        return jsonify({"error": "URL must be text."}), 400

    valid, result = validate_url(url)

    if not valid:
        return jsonify({"error": result}), 400

    url = result

    try:
        result_data = predict_url(url)

        return jsonify({
            "url": url,
            **result_data
        })

    except Exception:
        app.logger.exception("API URL analysis failed")

        return jsonify({
            "error": "Unable to analyze this website."
        }), 500


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)
