import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------- HOME ---------------- #

@app.route("/")
def home():
    return render_template("login.html")


# ---------------- REGISTER ---------------- #

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        current_class = request.form["current_class"]
        school = request.form["school"]
        city = request.form["city"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Password does not match!"

        conn = sqlite3.connect("career_guidance.db")
        cursor = conn.cursor()

        try:
            cursor.execute("""
            INSERT INTO students
            (first_name,last_name,email,phone,current_class,school,city,password)
            VALUES(?,?,?,?,?,?,?,?)
            """, (
                first_name,
                last_name,
                email,
                phone,
                current_class,
                school,
                city,
                password
            ))

            conn.commit()

        except sqlite3.IntegrityError:
            conn.close()
            return "Email already registered!"

        conn.close()

        return render_template("assessment.html")

    return render_template("register.html")


# ---------------- ASSESSMENT ---------------- #

@app.route("/assessment")
def assessment():
    return render_template("assessment.html")


# ---------------- RECOMMENDATION ---------------- #

@app.route("/recommendation", methods=["GET", "POST"])
def recommendation():

    engineering = sum(int(request.form.get(f"q{i}", 3)) for i in [1,7,13,19,25])
    medical = sum(int(request.form.get(f"q{i}", 3)) for i in [2,8,14,20,26])
    business = sum(int(request.form.get(f"q{i}", 3)) for i in [3,9,15,21,27])
    arts = sum(int(request.form.get(f"q{i}", 3)) for i in [4,10,16,22,28])
    research = sum(int(request.form.get(f"q{i}", 3)) for i in [5,11,17,23,29])
    leadership = sum(int(request.form.get(f"q{i}", 3)) for i in [6,12,18,24,30])

    scores = {
        "Engineering": engineering,
        "Medical": medical,
        "Business": business,
        "Arts": arts,
        "Research": research,
        "Leadership": leadership
    }

    best = max(scores, key=scores.get)
    confidence = round((scores[best] / 25) * 100)

    if best == "Engineering":
        stream = "Science (PCM)"
        careers = ["Software Engineer","AI Engineer","Data Scientist","Cyber Security Engineer"]
        colleges = ["IIT Delhi","IIT Bombay","NIT Trichy","IIIT Hyderabad"]
        exams = ["JEE Main","JEE Advanced","BITSAT","VITEEE"]

    elif best == "Medical":
        stream = "Science (PCB)"
        careers = ["Doctor","Dentist","Pharmacist","Physiotherapist"]
        colleges = ["AIIMS Delhi","CMC Vellore","JIPMER","KGMU Lucknow"]
        exams = ["NEET"]

    elif best == "Business":
        stream = "Commerce"
        careers = ["Chartered Accountant","Business Analyst","Investment Banker","Entrepreneur"]
        colleges = ["SRCC Delhi","Christ University","NMIMS","Symbiosis"]
        exams = ["CUET","IPMAT","CAT"]

    elif best == "Arts":
        stream = "Arts / Humanities"
        careers = ["Graphic Designer","Animator","Journalist","Content Creator"]
        colleges = ["NID","NIFT","Delhi University","Jamia"]
        exams = ["NID DAT","NIFT","CUET"]

    elif best == "Research":
        stream = "Science"
        careers = ["Scientist","Research Analyst","Biotechnologist","Data Analyst"]
        colleges = ["IISc Bangalore","IISER Pune","IIT Madras","NIPER"]
        exams = ["IAT","GATE","CSIR NET"]

    else:
        stream = "Any Stream"
        careers = ["IAS Officer","IPS Officer","Project Manager","HR Manager"]
        colleges = ["LBSNAA","IIM Ahmedabad","XLRI","TISS"]
        exams = ["UPSC","CAT","XAT"]

    return render_template(
        "recommendation.html",
        best=best,
        scores=scores,
        confidence=confidence,
        stream=stream,
        careers=careers,
        colleges=colleges,
        exams=exams
    )


# ---------------- ADMIN ---------------- #

@app.route("/admin")
def admin():
    return render_template("admin.html")


# ---------------- MAIN ---------------- #

if __name__ == "__main__":
    app.run(debug=True)