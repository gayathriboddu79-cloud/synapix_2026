from flask import Flask, request, jsonify
from flask_cors import CORS
from database import students, internships
from scoring_engine import calculate_score
from fairness_checker import check_fairness
from explanation_engine import generate_explanation

app = Flask(__name__)
CORS(app)


@app.route("/add_student", methods=["POST"])
def add_student():
    data = request.json

    student = {
        "name": data["name"],
        "skills": data["skills"]
    }

    students.append(student)

    return jsonify({"message": "Student added successfully"})


@app.route("/add_internship", methods=["POST"])
def add_internship():
    data = request.json

    internship = {
        "title": data["title"],
        "required_skills": data["required_skills"]
    }

    internships.append(internship)

    return jsonify({"message": "Internship added successfully"})


@app.route("/match", methods=["GET"])
def match_students():

    if not internships:
        return jsonify({"error": "No internship available"})

    internship = internships[-1]
    results = []

    for student in students:
        score, percent, breakdown = calculate_score(student, internship)
        explanation = generate_explanation(breakdown)
        fairness = check_fairness()

        results.append({
            "name": student["name"],
            "score": score,
            "match_percent": percent,
            "explanation": explanation,
            "fairness": fairness
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)