# ==========================================================
#        TECH CAREER INTELLIGENCE PROFILER  
# ==========================================================


# ------------------ UI Helpers ------------------

def line():
    print("=" * 65)


def section(title):
    print("\n" + "-" * 65)
    print(title.center(65))
    print("-" * 65)


# ------------------ Welcome Screen ------------------

def welcome():
    line()
    print("TECH CAREER INTELLIGENCE & PERSONALITY PROFILER".center(65))
    line()
    print("Instructions:")
    print("Rate each statement from 1 to 5")
    print("1 = Strongly Disagree")
    print("5 = Strongly Agree")
    line()


# ------------------ Input Handling ------------------

def ask(question):
    while True:
        try:
            value = int(input(f"{question} (1-5): "))
            if 1 <= value <= 5:
                return value
            else:
                print("⚠ Please enter a number between 1 and 5.")
        except:
            print("⚠ Invalid input. Please enter a number.")


# ------------------ Skill Assessment ------------------

def collect_skills():
    section("PERSONALITY & SKILL ASSESSMENT")

    skills = {}
    skills["logic"] = ask("I enjoy solving logical and algorithmic problems")
    skills["math"] = ask("I am comfortable with mathematics and statistics")
    skills["data"] = ask("I like analyzing patterns in data")
    skills["systems"] = ask("I think about how systems work internally")
    skills["creativity"] = ask("I enjoy creative design and visual thinking")
    skills["security"] = ask("I am curious about digital security and ethical hacking")
    skills["automation"] = ask("I like automating repetitive tasks")
    skills["communication"] = ask("I can clearly explain technical ideas")
    skills["debugging"] = ask("I am patient while fixing errors and debugging")
    skills["ux"] = ask("I care about how users experience software")

    return skills


# ------------------ Career Scoring Engine ------------------

def calculate_scores(s):

    careers = {
        "Data Engineer": 0,
        "Data Scientist": 0,
        "Machine Learning Engineer": 0,
        "Backend Developer": 0,
        "Frontend Developer": 0,
        "Full Stack Developer": 0,
        "DevOps Engineer": 0,
        "Cybersecurity Analyst": 0,
        "UI/UX Designer": 0
    }

    # Data Engineer
    careers["Data Engineer"] += s["systems"] * 1.5
    careers["Data Engineer"] += s["data"] * 1.4
    careers["Data Engineer"] += s["automation"] * 1.3
    careers["Data Engineer"] += s["debugging"] * 1.0

    # Data Scientist
    careers["Data Scientist"] += s["math"] * 1.5
    careers["Data Scientist"] += s["data"] * 1.5
    careers["Data Scientist"] += s["logic"] * 1.2

    # Machine Learning Engineer
    careers["Machine Learning Engineer"] += s["math"] * 1.4
    careers["Machine Learning Engineer"] += s["logic"] * 1.3
    careers["Machine Learning Engineer"] += s["data"] * 1.2

    # Backend Developer
    careers["Backend Developer"] += s["systems"] * 1.4
    careers["Backend Developer"] += s["logic"] * 1.3
    careers["Backend Developer"] += s["debugging"] * 1.2

    # Frontend Developer
    careers["Frontend Developer"] += s["creativity"] * 1.5
    careers["Frontend Developer"] += s["ux"] * 1.4
    careers["Frontend Developer"] += s["communication"] * 1.0

    # Full Stack Developer
    careers["Full Stack Developer"] += s["logic"] * 1.2
    careers["Full Stack Developer"] += s["systems"] * 1.2
    careers["Full Stack Developer"] += s["creativity"] * 1.0

    # DevOps Engineer
    careers["DevOps Engineer"] += s["automation"] * 1.5
    careers["DevOps Engineer"] += s["systems"] * 1.3
    careers["DevOps Engineer"] += s["debugging"] * 1.2

    # Cybersecurity Analyst
    careers["Cybersecurity Analyst"] += s["security"] * 1.6
    careers["Cybersecurity Analyst"] += s["logic"] * 1.2
    careers["Cybersecurity Analyst"] += s["systems"] * 1.1

    # UI/UX Designer
    careers["UI/UX Designer"] += s["creativity"] * 1.6
    careers["UI/UX Designer"] += s["ux"] * 1.5
    careers["UI/UX Designer"] += s["communication"] * 1.0

    return careers


# ------------------ Personality Detection ------------------

def detect_personality(s):

    if s["math"] >= 4 and s["logic"] >= 4:
        return "Analytical Architect"

    elif s["creativity"] >= 4 and s["ux"] >= 4:
        return "Creative Visionary"

    elif s["automation"] >= 4 and s["systems"] >= 4:
        return "Systems Optimizer"

    elif s["security"] >= 4:
        return "Security Defender"

    else:
        return "Balanced Tech Explorer"


# ------------------ Career Skills Database ------------------

def career_skills():

    return {
        "Data Engineer": ["Python", "SQL", "Apache Spark", "AWS/GCP", "ETL Pipelines"],
        "Data Scientist": ["Python", "Pandas", "Statistics", "Machine Learning", "Data Visualization"],
        "Machine Learning Engineer": ["Deep Learning", "TensorFlow", "Model Deployment", "MLOps"],
        "Backend Developer": ["APIs", "Databases", "System Design", "Django/Node.js"],
        "Frontend Developer": ["HTML", "CSS", "JavaScript", "React", "UI Principles"],
        "Full Stack Developer": ["Frontend + Backend", "Databases", "REST APIs"],
        "DevOps Engineer": ["Docker", "Kubernetes", "CI/CD", "Linux", "Cloud"],
        "Cybersecurity Analyst": ["Network Security", "Ethical Hacking", "SIEM Tools"],
        "UI/UX Designer": ["Figma", "User Research", "Wireframing", "Design Systems"]
    }


# ------------------ Fit Level Classification ------------------

def fit_level(percent):

    if percent >= 85:
        return "Excellent Fit"
    elif percent >= 70:
        return "Strong Fit"
    elif percent >= 55:
        return "Moderate Fit"
    else:
        return "Explore Further"


# ------------------ Main Program ------------------

def main():

    welcome()

    skills = collect_skills()
    careers = calculate_scores(skills)
    sorted_careers = sorted(careers.items(), key=lambda x: x[1], reverse=True)

    personality = detect_personality(skills)
    skills_data = career_skills()

    max_score = sorted_careers[0][1]

    section("CAREER MATCH REPORT")

    print("Personality Type:", personality)
    print()

    for i in range(3):

        name = sorted_careers[i][0]
        score = sorted_careers[i][1]
        percent = round((score / max_score) * 100, 2)

        print(f"{i+1}. {name}")
        print(f"   Match Score: {percent}%  →  {fit_level(percent)}")
        print("   Recommended Skills to Start:")

        for skill in skills_data[name]:
            print("     •", skill)

        print()

    line()
    print("End of Career Analysis")
    line()


# Run Program
main()
