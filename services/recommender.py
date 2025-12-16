from services.llm_engine import generate_ai_suggestions

def generate_recommendations(sections):
    feedback = {}

    for sec, data in sections.items():
        if data["level"] != "Strong":
            feedback[sec] = generate_ai_suggestions(
                section=sec,
                missing_keywords=data["missing"]
            )

    return feedback
