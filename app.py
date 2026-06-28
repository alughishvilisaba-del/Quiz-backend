import requests
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ⚠️ აქ ჩასვამ შენს Payze API გასაღებებს, როცა დარეგისტრირდები
PAYZE_API_KEY = "შენი_PAYZE_API_KEY_აქ"
PAYZE_API_SECRET = "შენი_PAYZE_API_SECRET_აქ"


@app.route("/api/create-payment", methods=["POST"])
def create_payment():
    url = "https://payze.io/v2/api/payment"

    headers = {
        "Authorization": f"Bearer {PAYZE_API_KEY}:{PAYZE_API_SECRET}",
        "Content-Type": "application/json",
    }

    payload = {
        "source": "Card",
        "amount": 4.99,
        "currency": "GEL",
        "language": "KA",
        "hooks": {
            "successUrl": "https://flourishing-malasada-ae211c.netlify.app/?status=success",
            "failUrl": "https://flourishing-malasada-ae211c.netlify.app/?status=fail",
        },
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return jsonify({"redirect_url": data["response"]["redirectUrl"]})
        else:
            return (
                jsonify(
                    {"error": "გადახდის ბმულის შექმნა ვერ მოხერხდა"}
                ),
                400,
            )
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
