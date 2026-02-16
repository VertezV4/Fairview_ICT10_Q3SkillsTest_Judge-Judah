from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    error = ""
    if request.method == "POST":
        password = request.form.get("password")
        min_length = 8

        if len(password) < min_length:
            remaining = min_length - len(password)
            error = f"Your password is too short. Add at least {remaining} more character/s to proceed."

    return render_template("index.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)