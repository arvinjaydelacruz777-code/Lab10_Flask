from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

STUDENT_NAME = "DELA CRUZ"
STUDENT_ID = "TUPM-26-1251"

tasks = []
notes = []

@app.route("/", methods=["GET", "POST"])
@app.route("/calculator", methods=["GET", "POST"])
def calculator():

    result = None
    error = None
    if request.method == "POST":
        try:
            num1 = float(request.form.get("num1", 0))
            num2 = float(request.form.get("num2", 0))
            op = request.form.get("operation")
            if op == "add":
                result = num1 + num2
            elif op == "sub":
                result = num1 - num2
            elif op == "mul":
                result = num1 * num2
            elif op == "div":
                if num2 == 0:
                    error = "Cannot divide by zero."
                else:
                    result = num1 / num2
        except ValueError:
            error = "Please enter valid numbers."
    return render_template(
        "calculator.html",
        result=result,
        error=error,
        student_name=STUDENT_NAME,
        student_id=STUDENT_ID
    )

@app.route("/todo", methods=["GET", "POST"])
def todo():
    if request.method == "POST":
        task = request.form.get("task", "").strip()
        if task:
            tasks.append(task)
        return redirect(url_for("todo"))
    return render_template(
        "todo.html",
        tasks=tasks,
        student_name=STUDENT_NAME,
        student_id=STUDENT_ID
    )

@app.route("/todo/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for("todo"))

@app.route("/notes", methods=["GET", "POST"])
def notes_app():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        if title and content:
            notes.append({"title": title, "content": content})
        return redirect(url_for("notes_app"))
    return render_template(
        "notes.html",
        notes=notes,
        student_name=STUDENT_NAME,
        student_id=STUDENT_ID
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)
