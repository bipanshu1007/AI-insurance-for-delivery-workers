from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 🔥 Fix CORS issue


# 🧠 Core Claim Logic
def calculate_claim(weather, temperature, aqi, movement_score, location_pattern):

    risk_score = 0

    # 🌧 Weather condition
    if weather == "rain":
        risk_score += 3
    elif weather == "storm":
        risk_score += 5

    # 🌡 Temperature condition
    if temperature > 45:
        risk_score += 5
    elif temperature > 40:
        risk_score += 3

    # 🌫 Pollution condition
    if aqi > 400:
        risk_score += 5
    elif aqi > 300:
        risk_score += 3

    # 🚶 Movement validation (anti-spoofing)
    if movement_score is not None and movement_score < 2:
        return {
            "status": "flagged",
            "amount": 0,
            "message": "⚠️ Low movement detected (possible spoofing)"
        }

    # 🚨 Group fraud detection
    if location_pattern == "same_many_users":
        return {
            "status": "flagged",
            "amount": 0,
            "message": "⚠️ Coordinated fraud suspected"
        }

    # 💰 Claim decision
    if risk_score >= 8:
        return {
            "status": "approved",
            "amount": 700,
            "message": "✅ High risk payout"
        }
    elif risk_score >= 5:
        return {
            "status": "approved",
            "amount": 500,
            "message": "✅ Medium risk payout"
        }
    elif risk_score >= 3:
        return {
            "status": "approved",
            "amount": 300,
            "message": "✅ Low risk payout"
        }
    else:
        return {
            "status": "rejected",
            "amount": 0,
            "message": "❌ No significant disruption"
        }


# 🔗 API Route
@app.route('/check-claim', methods=['POST'])
def check_claim():
    data = request.json

    weather = data.get("weather", "normal")
    temperature = data.get("temperature", 30)
    aqi = data.get("aqi", 100)
    movement_score = data.get("movement_score", 3)
    location_pattern = data.get("location_pattern", "normal")

    result = calculate_claim(
        weather,
        temperature,
        aqi,
        movement_score,
        location_pattern
    )

    return jsonify(result)


# ▶️ Run server
if __name__ == '__main__':
    app.run(debug=True)