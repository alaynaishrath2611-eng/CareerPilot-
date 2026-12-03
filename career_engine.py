
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "roles.json"


def load_roles():
    with open(DATABASE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def match_careers(student_skills, preferred_domain=None):
    roles = load_roles()
    results = []

    for role_name, role_data in roles.items():
        required_skills = role_data["skills"]

        total_weight = sum(required_skills.values())
        matched_weight = 0

        matched_skills = []
        missing_skills = []

        for skill, importance in required_skills.items():
            student_level = student_skills.get(skill, 0)

            matched_weight += min(student_level, importance)

            if student_level > 0:
                matched_skills.append(skill)

            if student_level < importance:
                missing_skills.append(skill)

        score = round((matched_weight / total_weight) * 100)

        domain_bonus = (
            10 if preferred_domain == role_data["domain"] else 0
        )

        final_score = min(
            100,
            round(score * 0.9 + domain_bonus)
        )

        results.append({
            "role": role_name,
            "domain": role_data["domain"],
            "match_score": final_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        })

    return sorted(
        results,
        key=lambda item: item["match_score"],
        reverse=True
    )


def analyze_skill_gap(role_name, student_skills):
    roles = load_roles()

    if role_name not in roles:
        raise ValueError("Career role not found in database.")

    required = roles[role_name]["skills"]
    gaps = []

    for skill, required_level in required.items():
        current_level = student_skills.get(skill, 0)

        if current_level < required_level:
            gaps.append({
                "skill": skill,
                "current_level": current_level,
                "required_level": required_level,
                "gap": required_level - current_level,
                "importance": required_level
            })

    return sorted(
        gaps,
        key=lambda item: (
            item["importance"],
            item["gap"]
        ),
        reverse=True
    )


def generate_learning_roadmap(skill_gaps, study_hours=10):

    learning_resources = {
        "Python": "https://www.python.org/about/gettingstarted/",
        "Mathematics": "https://www.khanacademy.org/math",
        "Statistics": "https://www.khanacademy.org/math/statistics-probability",
        "Machine Learning": "https://developers.google.com/machine-learning/crash-course",
        "Deep Learning": "https://www.deeplearning.ai/",
        "SQL": "https://sqlbolt.com/",
        "Git": "https://git-scm.com/doc",
        "Model Deployment": "https://docs.streamlit.io/",
        "Pandas": "https://pandas.pydata.org/docs/getting_started/",
        "Data Visualization": "https://www.kaggle.com/learn/data-visualization",
        "HTML": "https://developer.mozilla.org/en-US/docs/Learn_web_development",
        "CSS": "https://developer.mozilla.org/en-US/docs/Web/CSS",
        "JavaScript": "https://javascript.info/",
        "React": "https://react.dev/learn",
        "API Integration": "https://developer.mozilla.org/en-US/docs/Web/API",
        "Responsive Design": "https://web.dev/learn/design/",
        "Java": "https://dev.java/learn/",
        "Data Structures": "https://www.geeksforgeeks.org/data-structures/",
        "API Development": "https://fastapi.tiangolo.com/tutorial/",
        "Database Design": "https://www.postgresql.org/docs/",
        "Networking": "https://skillsforall.com/",
        "Linux": "https://linuxjourney.com/",
        "Cybersecurity Fundamentals": "https://www.netacad.com/",
        "Operating Systems": "https://www.geeksforgeeks.org/operating-systems/"
    }

    selected_gaps = skill_gaps[:12]
    roadmap = []

    if not selected_gaps:
        return [{
            "week": 1,
            "skill": "Portfolio Development",
            "task": "Build a project demonstrating your existing skills.",
            "hours": study_hours,
            "resource": "https://github.com/"
        }]

    for index, gap in enumerate(selected_gaps):
        skill = gap["skill"]

        roadmap.append({
            "week": index + 1,
            "skill": skill,
            "task": f"Learn {skill} and complete a practical exercise.",
            "hours": study_hours,
            "resource": learning_resources.get(
                skill,
                "https://www.khanacademy.org/"
            )
        })

    return roadmap
