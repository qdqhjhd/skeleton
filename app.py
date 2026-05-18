# pyrefly: ignore [missing-import]
from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        username = request.form.get("username")

        command = ["python", "-m", "sherlock_project", username]

        process = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        result = process.stdout + process.stderr

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)