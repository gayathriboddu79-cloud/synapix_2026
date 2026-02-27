def generate_explanation(breakdown):
    explanation_text = ""

    for item in breakdown:
        explanation_text += (
            f"{item['skill']} → "
            f"Level {item['student_level']} × "
            f"Weight {item['weight']} = "
            f"{item['score']}\n"
        )

    return explanation_text