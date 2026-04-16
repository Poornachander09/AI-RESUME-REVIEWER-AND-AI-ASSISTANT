print("App starting...")
from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_list = [
    "python", "java", "c", "sql", "machine learning",
    "html", "css", "javascript", "react"
]

# Extract text
def extract_text(file):
    pdf = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

# Find skills
def find_skills(text):
    return [skill for skill in skills_list if skill in text]

# Smart suggestions
def give_suggestions(skills, text):
    suggestions = []

    if "projects" not in text:
        suggestions.append("Add at least 2 projects to your resume")

    if "internship" not in text:
        suggestions.append("Include internship experience")

    if len(skills) < 4:
        suggestions.append("Add more technical skills")

    if "summary" not in text:
        suggestions.append("Add a professional summary section")

    return suggestions

# Job matching
def job_match(resume_text, job_desc):
    resume_words = set(resume_text.split())
    job_words = set(job_desc.lower().split())

    if len(job_words) == 0:
        return 0

    score = len(resume_words & job_words) / len(job_words)
    return round(score * 100, 2)

# Chatbot
def chatbot_response(msg):
    msg = msg.lower()

    if "job" in msg:
        return "Try LinkedIn, Naukri, and Indeed for job search."
    elif "skill" in msg:
        return "Learn Python, SQL, and communication skills."
    elif "resume" in msg:
        return "Keep resume clear, one page, and include projects."
    else:
        return "I can help with resume, skills, and jobs!"

# ✅ NEW FUNCTION: Suggest Job Roles
def suggest_roles(skills):
    roles = []

    if "python" in skills and "machine learning" in skills:
        roles.append("Machine Learning Engineer")

    if "python" in skills and "sql" in skills:
        roles.append("Data Analyst")

    if "html" in skills and "css" in skills:
        roles.append("Web Developer")

    if "java" in skills:
        roles.append("Java Developer")

    if not roles:
        roles.append("Fresher - Explore multiple roles")

    return roles

# ✅ NEW FUNCTION: Recommend Skills
def recommend_skills(skills):
    recommended = []

    if "python" not in skills:
        recommended.append("Python")

    if "sql" not in skills:
        recommended.append("SQL")

    if "machine learning" not in skills:
        recommended.append("Machine Learning")

    if "communication" not in skills:
        recommended.append("Communication Skills")

    return recommended

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('resume')
        job_desc = request.form.get('job_desc')
        chat_msg = request.form.get('chat_msg')

        # Chatbot
        if chat_msg:
            response = chatbot_response(chat_msg)
            return render_template('index.html', response=response)

        if file:
            text = extract_text(file)
            skills = find_skills(text)
            suggestions = give_suggestions(skills, text)

            # ✅ NEW FEATURES
            roles = suggest_roles(skills)
            recommended = recommend_skills(skills)

            score = min(len(skills) * 15, 100)

            match_score = None
            if job_desc:
                match_score = job_match(text, job_desc)

            return render_template('index.html',
                                   skills=skills,
                                   suggestions=suggestions,
                                   score=score,
                                   match_score=match_score,
                                   roles=roles,
                                   recommended=recommended)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)