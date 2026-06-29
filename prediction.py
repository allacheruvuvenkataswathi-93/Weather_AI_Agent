def predict(weather):
    humidity = weather["Humidity"]
    temperature = weather["Temperature"]
    wind = weather["Wind Speed"]

    score = 0

    if humidity >= 80:
        score += 40

    if temperature <= 28:
        score += 30

    if wind >= 5:
        score += 30

    if score >= 70:
        prediction = "Rain Expected"
        decision = "BUY"
    else:
        prediction = "No Rain Expected"
        decision = "SELL"

    return {
        "Prediction": prediction,
        "Decision": decision,
        "Confidence": score
    }