from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

STUDENT_NAME = "DELA CRUZ"
STUDENT_ID = "TUPM-26-1251"

@app.route("/")
def home():
    return render_template("index.html", student_name=STUDENT_NAME, student_id=STUDENT_ID)

@app.route("/about")
def about():
    return render_template("about.html", student_name=STUDENT_NAME, student_id=STUDENT_ID)

@app.route("/user/<username>")
def user_profile(username):
    return render_template("user.html", username=username, student_name=STUDENT_NAME, student_id=STUDENT_ID)

@app.route("/greet", methods=["GET", "POST"])
def greet():
    submitted_name = None
    message = None
    if request.method == "POST":
        submitted_name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()
    return render_template(
        "greet.html",
        submitted_name=submitted_name,
        message=message,
        student_name=STUDENT_NAME,
        student_id=STUDENT_ID
    )

@app.route("/api/student")
def student_api():
    return jsonify({
        "name": STUDENT_NAME,
        "student_id": STUDENT_ID,
        "course": "Computer Programming 1",
        "activity": "Laboratory Activity 10: Flask Web Development"
    })

if __name__ == "__main__":
    app.run(debug=True)
