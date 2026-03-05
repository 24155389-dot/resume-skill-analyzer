skills = [
"python",
"machine learning",
"deep learning",
"data analysis",
"tensorflow",
"pytorch",
"nlp",
"sql",
"c++"
]

def extract_skills(text):

    text = text.lower()
    found = []

    for skill in skills:
        if skill in text:
            found.append(skill)

    return found


def missing_skills(resume_skills, job_text):

    job_text = job_text.lower()

    missing = []

    for skill in skills:
        if skill in job_text and skill not in resume_skills:
            missing.append(skill)

    return missing