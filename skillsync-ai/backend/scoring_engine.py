def calculate_score(student, internship):
    score = 0
    breakdown = []
    total_possible = 0

    student_skills = student.get("skills", {})
    required_skills = internship.get("required_skills", {})

    for skill, weight in required_skills.items():
        student_level = student_skills.get(skill, 0)

        skill_score = student_level * weight
        score += skill_score
        total_possible += 3 * weight  # max level = 3

        breakdown.append({
            "skill": skill,
            "student_level": student_level,
            "weight": weight,
            "score": skill_score
        })

    match_percent = 0
    if total_possible > 0:
        match_percent = round((score / total_possible) * 100, 2)

    return score, match_percent, breakdown