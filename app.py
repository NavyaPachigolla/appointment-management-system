from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

class Appointment:
    def __init__(self, name, date_time):
        self.name = name
        self.date_time = date_time

appointments = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        date_time = datetime.strptime(
            request.form["datetime"], "%Y-%m-%dT%H:%M"
        )
        appointments.append(Appointment(name, date_time))

    return render_template("index.html", appointments=appointments)

if __name__ == "__main__":
    app.run(debug=True)
