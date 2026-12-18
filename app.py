from flask import Flask, render_template, request
from algorithms.learning_roadmap import get_learning_plan
import json

from database import initialize_database, save_student
from algorithms.career_matching import (
    calculate_match,
    find_skill_gap
)
from algorithms.ranking import rank_careers

app = Flask(__name__)

initialize_database()

with open("data/careers.json", "r", encoding="utf-8") as file:
    CAREERS = json.load(file)


@app.route("/")
def home():
    all_skills = sorted({
        skill
        for career in CAREERS
        for skill in career["skills"]
    })

    return render_template(
        "index.html",
        skills=all_skills
    )


@app.route("/recommend", methods=["POST"])
def recommend():
    name = request.form.get("name", "").strip()

    selected_skills = request.form.getlist("skills")

    if not name or not selected_skills:
        return "Please enter your name and select skills.", 400

    save_student(name, selected_skills)

    recommendations = []

    for career in CAREERS:
        score = calculate_match(
            selected_skills,
            career["skills"]
        )

        gap = find_skill_gap(
            selected_skills,
            career["skills"]
        )

        recommendations.append({
            "name": career["name"],
            "description": career["description"],
            "skills": career["skills"],
            "roadmap": career["roadmap"],
            "match_score": score,
            "skill_gap": gap
        })

    ranked_careers = rank_careers(recommendations)

    return render_template(
        "results.html",
        name=name,
        careers=ranked_careers
    )

@app.route("/roadmap/<career_name>")
def roadmap(career_name):
    career = next(
        (item for item in CAREERS
         if item["name"] == career_name),
        None
    )

    if career is None:
        return "Career not found", 404

    return render_template(
        "roadmap.html",
        career=career
    )

@app.route("/learn/<skill_slug>")
def learn_skill(skill_slug):
    skill_name = skill_slug.replace("-", " ")
    plan = get_learning_plan(skill_name)

    return render_template(
        "learn.html",
        plan=plan,
        skill_name=skill_name
    )



if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
from algorithms.learning_roadmap import get_learning_plan
import json

from database import initialize_database, save_student
from algorithms.career_matching import (
    calculate_match,
    find_skill_gap
)
from algorithms.ranking import rank_careers

app = Flask(__name__)

initialize_database()

with open("data/careers.json", "r", encoding="utf-8") as file:
    CAREERS = json.load(file)


@app.route("/")
def home():
    all_skills = sorted({
        skill
        for career in CAREERS
        for skill in career["skills"]
    })

    return render_template(
        "index.html",
        skills=all_skills
    )


@app.route("/recommend", methods=["POST"])
def recommend():
    name = request.form.get("name", "").strip()

    selected_skills = request.form.getlist("skills")

    if not name or not selected_skills:
        return "Please enter your name and select skills.", 400

    save_student(name, selected_skills)

    recommendations = []

    for career in CAREERS:
        score = calculate_match(
            selected_skills,
            career["skills"]
        )

        gap = find_skill_gap(
            selected_skills,
            career["skills"]
        )

        recommendations.append({
            "name": career["name"],
            "description": career["description"],
            "skills": career["skills"],
            "roadmap": career["roadmap"],
            "match_score": score,
            "skill_gap": gap
        })

    ranked_careers = rank_careers(recommendations)

    return render_template(
        "results.html",
        name=name,
        careers=ranked_careers
    )

@app.route("/roadmap/<career_name>")
def roadmap(career_name):
    career = next(
        (item for item in CAREERS
         if item["name"] == career_name),
        None
    )

    if career is None:
        return "Career not found", 404

    return render_template(
        "roadmap.html",
        career=career
    )

@app.route("/learn/<skill_slug>")
def learn_skill(skill_slug):
    skill_name = skill_slug.replace("-", " ")
    plan = get_learning_plan(skill_name)

    return render_template(
        "learn.html",
        plan=plan,
        skill_name=skill_name
    )
if __name__ == "__main__":
    app.run(debug=True)
