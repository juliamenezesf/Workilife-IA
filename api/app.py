from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

mood_model = joblib.load("../models/mood_model.pkl")
mood_vectorizer = joblib.load("../models/mood_vectorizer.pkl")
stress_model = joblib.load("../models/stress_model.pkl")

@app.route("/predict/mood", methods=["POST"])
def predict_mood():
    data = request.get_json()

    text = data.get("text", "")
    score = data.get("score", 3)

  
    text_vec = mood_vectorizer.transform([text]).toarray()

    X = np.hstack([text_vec, np.array([[score]])])

    pred = mood_model.predict(X)[0]

    return jsonify({
        "mood": pred,
        "input": {
            "text": text,
            "score": score
        }
    })


@app.route("/predict/stress", methods=["POST"])
def predict_stress():
    data = request.get_json()

    hours_meetings = data.get("hours_meetings", 0)
    hours_focus = data.get("hours_focus", 0)
    num_tasks = data.get("num_tasks", 0)
    first_meeting_hour = data.get("first_meeting_hour", 9)

    X = np.array([[
        hours_meetings,
        hours_focus,
        num_tasks,
        first_meeting_hour
    ]])

    stress_score = float(stress_model.predict(X)[0])

    return jsonify({
        "stress_score": round(stress_score, 2),
        "input": {
            "hours_meetings": hours_meetings,
            "hours_focus": hours_focus,
            "num_tasks": num_tasks,
            "first_meeting_hour": first_meeting_hour
        }
    })


@app.route("/suggestions", methods=["POST"])
def suggestions():
    data = request.get_json() or {}

    mood_req = {
        "text": data.get("mood_text", ""),
        "score": data.get("mood_score", 3)
    }

    stress_req = {
        "hours_meetings": data.get("hours_meetings", 0),
        "hours_focus": data.get("hours_focus", 0),
        "num_tasks": data.get("num_tasks", 0),
        "first_meeting_hour": data.get("first_meeting_hour", 9)
    }

    text_vec = mood_vectorizer.transform([mood_req["text"]]).toarray()
    X_mood = np.hstack([text_vec, np.array([[mood_req["score"]]])])
    mood = mood_model.predict(X_mood)[0]

    X_stress = np.array([[
        stress_req["hours_meetings"],
        stress_req["hours_focus"],
        stress_req["num_tasks"],
        stress_req["first_meeting_hour"]
    ]])
    stress_score = float(stress_model.predict(X_stress)[0])

    recs = []

    if stress_score > 70 or mood == "negativo":
        recs.append("Faça uma pausa de 10 minutos longe da tela.")
    if stress_score > 50:
        recs.append("Dê uma caminhada curta ou faça alguns alongamentos.")
    if mood == "neutro" and stress_score < 40:
        recs.append("Reserve 20 minutos para uma atividade de lazer.")
    if not recs:
        recs.append("Seu nível de estresse está controlado. Continue assim!")

    return jsonify({
        "mood": mood,
        "stress_score": round(stress_score, 2),
        "recommendations": recs
    })

@app.route("/")
def home():
    return {"message": "API funcionando!"}

if __name__ == "__main__":
    app.run(debug=True)

    
