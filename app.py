
from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "mamidalasaikeerthana@123",
    "database": "placement_predictor"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


# Prediction calculation
def calculate_prediction(technical, aptitude, academics, interview):

    score = (
        technical * 0.35 +
        aptitude * 0.25 +
        academics * 0.20 +
        interview * 0.20
    )

    score = round(score, 2)

    if score >= 75:
        category = "High"
        message = "Your placement readiness is strong."

    elif score >= 50:
        category = "Moderate"
        message = "You need to improve some skills."

    else:
        category = "Needs Improvement"
        message = "Focus on improving your technical skills."

    return score, category, message


# Skill suggestions
RECOMMENDED_SKILLS = {
    "python": "Practice Python programming.",
    "sql": "Learn SQL queries and joins.",
    "html": "Practice HTML webpage development.",
    "css": "Learn responsive CSS design.",
    "javascript": "Practice JavaScript and DOM."
}


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        try:
            name = request.form["name"].strip()
            email = request.form["email"].strip()

            technical = float(request.form["technical_score"])
            aptitude = float(request.form["aptitude"])
            academics = float(request.form["academics"])
            interview = float(request.form["interview"])

            skills = [
                s.lower()
                for s in request.form.getlist("skills")
            ]

            if not name or not email:
                raise ValueError("Name and email are required.")

            scores = [technical, aptitude, academics, interview]

            if any(s < 0 or s > 100 for s in scores):
                raise ValueError("Scores must be between 0 and 100.")

            score, category, message = calculate_prediction(
                technical, aptitude, academics, interview
            )

            skill_gaps = [
                skill for skill in RECOMMENDED_SKILLS
                if skill not in skills
            ]

            suggestions = [
                RECOMMENDED_SKILLS[skill]
                for skill in skill_gaps
            ]

            # Save data into MySQL
            connection = get_connection()
            cursor = connection.cursor()

            query = """
            INSERT INTO students
            (name, email, technical_score, aptitude_score,
            academic_score, interview_score, skills,
            readiness_score, category)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                name, email, technical, aptitude,
                academics, interview,
                ", ".join(skills), score, category
            )

            cursor.execute(query, values)
            connection.commit()

            cursor.close()
            connection.close()

            return render_template(
                "result.html",
                name=name,
                overall=score,
                category=category,
                message=message,
                skill_gaps=skill_gaps,
                suggestions=suggestions
            )

        except ValueError as error:
            return render_template(
                "index.html", error=str(error)
            )

        except Error as error:
            return render_template(
                "index.html",
                error="Database error: " + str(error)
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
