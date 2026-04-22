# Common tech skills list (you can expand later)
SKILLS = [
    "python", "machine learning", "deep learning", "nlp",
    "pandas", "numpy", "scikit-learn", "tensorflow",
    "keras", "sql", "excel", "data analysis",
    "matplotlib", "seaborn", "flask", "streamlit"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))