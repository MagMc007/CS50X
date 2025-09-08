import os

from cs50 import SQL
from flask import Flask, flash, jsonify, redirect, render_template, request, session

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///birthdays.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        # TODO: Add the user's entry into the database
        name = request.form.get("name")
        month = request.form.get("month")
        day = request.form.get("day")


        if not (1<=int(month)<=12) or not (1<=int(day)<=31):
            message = "Day in not in range [1,31] or month not in range [1,12]"
            return render_template("error.html", message=message)


        # check if the person with the same data is in db
        exists = db.execute(
            "SELECT * FROM birthdays WHERE name=? AND month=? AND day=?", name, month, day
        )

        if exists:
            message = "This data already exists in database"
            return render_template("error.html",message=message)

        db.execute(
            "INSERT INTO birthdays(name, month, day) VALUES(?,?,?)", name.capitalize(), month, day
        )
        return redirect("/")
    else:
        # TODO: Display the entries in the database on index.html
        birthdays = db.execute(
            "SELECT * FROM birthdays"
        )
        return render_template("index.html", birthdays=birthdays)



