from flask import Flask, render_template, request
from task import JobApplicationTask

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "1234"

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/home", methods=["POST"])
def home():

    username = request.form["username"]
    password = request.form["password"]

    if username == USERNAME and password == PASSWORD:
        return render_template("home.html")

    return render_template("login.html",
                           error="Invalid Username or Password")


@app.route("/generate", methods=["POST"])
def generate():

    company = request.form["company"]
    job_title = request.form["job_title"]
    candidate = request.form["candidate"]
    job_description = request.form["job_description"]

    task = JobApplicationTask()

    result = task.run(
        company,
        job_title,
        candidate,
        job_description
    )

    return render_template("result.html",
                           cover_letter=result)


if __name__ == "__main__":
    app.run(debug=True)