from flask import Flask, request, render_template

app = Flask(__name__)

# --- Expanded Career database ---
career_db = {
    "Data Scientist": {
        "skills": ["Python", "Statistics", "Machine Learning"],
        "interests": ["Technology", "Problem-Solving"],
        "performance_threshold": 70
    },
    "Entrepreneur": {
        "skills": ["Leadership", "Communication", "Creativity"],
        "interests": ["Business", "Innovation"],
        "performance_threshold": 60
    },
    "Software Engineer": {
        "skills": ["Python", "Java", "Problem-Solving"],
        "interests": ["Technology", "Building Products"],
        "performance_threshold": 65
    },
    "Teacher": {
        "skills": ["Communication", "Patience", "Organization"],
        "interests": ["Education", "Helping Others"],
        "performance_threshold": 55
    },
    "UX Designer": {
        "skills": ["Creativity", "Design Thinking", "User Research"],
        "interests": ["Visual Design", "User Experience"],
        "performance_threshold": 60
    },
    "Doctor": {
        "skills": ["Patience", "Medical Knowledge", "Critical Thinking"],
        "interests": ["Helping Others", "Health"],
        "performance_threshold": 75
    },
    "Lawyer": {
        "skills": ["Communication", "Critical Thinking", "Research"],
        "interests": ["Justice", "Debate"],
        "performance_threshold": 70
    },
    "Civil Engineer": {
        "skills": ["Mathematics", "Project Management", "Problem-Solving"],
        "interests": ["Infrastructure", "Technology"],
        "performance_threshold": 65
    },
    "Graphic Designer": {
        "skills": ["Creativity", "Adobe Suite", "Visual Communication"],
        "interests": ["Art", "Design"],
        "performance_threshold": 55
    },
    "AI Engineer": {
        "skills": ["Python", "Deep Learning", "Data Structures"],
        "interests": ["Artificial Intelligence", "Technology"],
        "performance_threshold": 75
    },
    "Mechanical Engineer": {
        "skills": ["CAD", "Mathematics", "Problem-Solving"],
        "interests": ["Machines", "Innovation"],
        "performance_threshold": 65
    },
    "Accountant": {
        "skills": ["Mathematics", "Attention to Detail", "Excel"],
        "interests": ["Finance", "Organization"],
        "performance_threshold": 60
    },
    "Psychologist": {
        "skills": ["Empathy", "Communication", "Research"],
        "interests": ["Human Behavior", "Helping Others"],
        "performance_threshold": 70
    },
    "Marketing Specialist": {
        "skills": ["Creativity", "Communication", "Analytics"],
        "interests": ["Business", "Innovation"],
        "performance_threshold": 60
    },
    "Cybersecurity Analyst": {
        "skills": ["Networking", "Python", "Problem-Solving"],
        "interests": ["Technology", "Security"],
        "performance_threshold": 70
    },
    "Biologist": {
        "skills": ["Research", "Observation", "Critical Thinking"],
        "interests": ["Nature", "Science"],
        "performance_threshold": 65
    },
    "Architect": {
        "skills": ["Creativity", "Mathematics", "Design"],
        "interests": ["Infrastructure", "Art"],
        "performance_threshold": 70
    },
    "Journalist": {
        "skills": ["Writing", "Communication", "Research"],
        "interests": ["Media", "Storytelling"],
        "performance_threshold": 60
    },
    "Chef": {
        "skills": ["Creativity", "Cooking", "Organization"],
        "interests": ["Food", "Innovation"],
        "performance_threshold": 55
    }
}

# --- Recommendation function ---
def recommend_careers(user_skills, user_interests, performance_score):
    recommendations = []
    for career, profile in career_db.items():
        skill_match = len(set(user_skills) & set(profile["skills"]))
        interest_match = len(set(user_interests) & set(profile["interests"]))

        skill_score = skill_match / len(profile["skills"]) if profile["skills"] else 0
        interest_score = interest_match / len(profile["interests"]) if profile["interests"] else 0
        performance_score_component = min(performance_score / profile["performance_threshold"], 1)

        score =((skill_score * 0.5) + (interest_score * 0.3) + (performance_score_component * 0.2))*100

        recommendations.append((career, round(score, 2)))

    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations[:5]   # ✅ Only return Top 5

# --- Flask route ---
@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    if request.method == "POST":
        skills_raw = request.form.get("skills", "")
        interests_raw = request.form.get("interests", "")
        performance_raw = request.form.get("performance", "")

        skills = [s.strip() for s in skills_raw.split(",") if s.strip()]
        interests = [i.strip() for i in interests_raw.split(",") if i.strip()]

        try:
            performance = int(performance_raw)
        except ValueError:
            performance = 0

        results = recommend_careers(skills, interests, performance)

    return render_template("index.html", results=results)