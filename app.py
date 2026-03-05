from flask import Flask, render_template, request
from resume_parser import extract_text
from skill_matcher import extract_skills, missing_skills

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['resume']
    job_desc = request.form['job_desc']

    # check if file uploaded
    if file.filename == "":
        return "Please upload a resume PDF file."

    try:
        text = extract_text(file)
    except:
        return "Error reading PDF. Please upload a valid PDF file."

    resume_skills = extract_skills(text)
    missing = missing_skills(resume_skills, job_desc)

    return f"""
    <h2>Analysis Result</h2>
    <b>Your Skills:</b> {resume_skills} <br><br>
    <b>Missing Skills:</b> {missing}
    """


if __name__ == "__main__":
    app.run(debug=True)