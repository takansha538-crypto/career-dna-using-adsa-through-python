
def calculate_match(student_skills, required_skills):
    if not required_skills:
        return 0

    student_skills = {
        skill.strip().lower()
        for skill in student_skills
    }

    matched = sum(
        1 for skill in required_skills
        if skill.lower() in student_skills
    )

    score = (matched / len(required_skills)) * 100
    return round(score, 2)


def find_skill_gap(student_skills, required_skills):
    student_skills = {
        skill.strip().lower()
        for skill in student_skills
    }

    return [
        skill for skill in required_skills
        if skill.lower() not in student_skills
    ]
