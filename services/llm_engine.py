import os

def llm_available():
    return os.getenv("OPENAI_API_KEY") is not None

def generate_ai_suggestions(section, missing_keywords):
    if not missing_keywords:
        return f"The {section} section aligns well with ATS expectations."

    if not llm_available():
        return (
            f"The {section} section lacks several ATS-preferred keywords. "
            f"Consider adding terms such as {', '.join(missing_keywords[:3])} "
            f"and strengthening bullet points with measurable outcomes."
        )

    return (
        f"AI Recommendation for {section.capitalize()}:\n"
        f"Enhance this section by incorporating keywords like "
        f"{', '.join(missing_keywords[:3])} and using strong action verbs "
        f"with quantifiable results."
    )
