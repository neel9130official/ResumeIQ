from services.recommender import generate_recommendations

# Standard ATS keyword bank (generic)
ATS_KEYWORDS = {
    "skills": [
        "python", "java", "sql", "machine learning", "flask", "django",
        "docker", "aws", "git", "linux", "api"
    ],
    "experience": [
        "developed", "implemented", "designed", "optimized",
        "managed", "led", "improved"
    ],
    "projects": [
        "project", "system", "application", "model", "analysis", "tool"
    ],
    "education": [
        "degree", "bachelor", "master", "engineering", "university"
    ]
}

def extract_sections(text):
    sections = {"skills": "", "experience": "", "projects": "", "education": ""}
    current = None

    for line in text.split("\n"):
        if "skill" in line:
            current = "skills"
        elif "experience" in line or "internship" in line:
            current = "experience"
        elif "project" in line:
            current = "projects"
        elif "education" in line or "degree" in line:
            current = "education"

        if current:
            sections[current] += line + " "

    return sections

def section_score(section_text, keywords):
    if not section_text.strip():
        return 0, keywords

    found = [k for k in keywords if k in section_text]
    score = int((len(found) / len(keywords)) * 100)
    missing = list(set(keywords) - set(found))

    return score, missing

def analyze_resume(resume_text):
    sections = extract_sections(resume_text)
    results = {}

    total_score = 0

    for sec, content in sections.items():
        score, missing = section_score(content, ATS_KEYWORDS[sec])
        total_score += score

        if score >= 65:
            level, color = "Strong", "green"
        elif score >= 40:
            level, color = "Moderate", "yellow"
        else:
            level, color = "Weak", "red"

        results[sec] = {
            "score": score,
            "level": level,
            "color": color,
            "missing": missing[:5]
        }

    overall = round(total_score / len(sections), 2)
    recommendations = generate_recommendations(results)

    return {
        "overall": overall,
        "sections": results,
        "recommendations": recommendations
    }
