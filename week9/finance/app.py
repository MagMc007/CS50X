import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    user_id = session["user_id"]
    # get the users data
    user_data = db.execute(
        """
    SELECT symbol, SUM(shares) as total_shares
    FROM transactions
    WHERE user_id = ?
    GROUP BY symbol
    HAVING total_shares > 0
    """,
        user_id
    )

    user_balance = db.execute(
        "SELECT cash FROM users WHERE id = ?", user_id
    )[0]["cash"]

    # store all the stocks current price and user data
    stocks = []
    total = user_balance
    for data in user_data:
        stock = lookup(data["symbol"])
        total_price = data["total_shares"] * stock["price"]
        stocks.append(
            {
                "symbol": data["symbol"],
                "shares": data["total_shares"],
                "price": usd(stock["price"]),
                "total": usd(total_price)
            }
        )
        total += total_price

    return render_template("index.html", stocks=stocks, cash=usd(user_balance), total=usd(total))


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == "POST":
        shares = request.form.get("shares")
        symbol = request.form.get("symbol")

        # if they are not entered
        if not shares or not symbol:
            return apology("All fields must be filled")
        # share must be positive
        try:
            shares = int(shares)
        except ValueError:
            return apology("Shares must be an integer")

        if shares <= 0:
            return apology("Shares must be POSITIVE")

        # lookup the symbol
        stock = lookup(symbol)
        if not stock:
            return apology("Invalid Symbol")

        # check if user can afford those shares
        total = stock["price"] * shares
        user_id = session["user_id"]

        user_balance = db.execute(
            "SELECT cash FROM users WHERE id = ?", user_id
        )
        user_balance = user_balance[0]["cash"]

        if total > user_balance:
            return apology("Your balance is low")

        # complete the transaction
        db.execute(
            "INSERT INTO transactions(user_id, symbol, shares, price) VALUES (?,?,?,?)", user_id, symbol, shares, stock[
                "price"]
        )
        user_balance -= total
        db.execute(
            "UPDATE users SET cash = ? WHERE id = ?", user_balance, user_id
        )
        flash("Bought")
        return redirect("/")
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    user_id = session["user_id"]
    user_transact = db.execute(
        "SELECT * FROM transactions WHERE user_id = ?", user_id
    )

    return render_template("history.html", user_transact=user_transact)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    if request.method == "POST":
        symbol = request.form.get("symbol")
        if not symbol:
            return apology("All fields must be filled")

        stock = lookup(symbol)
        if not stock:
            return apology("Invalid Symbol")
        return render_template("quoted.html", stock=stock)
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        password1 = request.form.get("password")
        password2 = request.form.get("confirmation")

        # make sure all are entered
        if not username or not password1 or not password2:
            return apology("All fields must be filled!")

        # check if the passwords are the same
        if password1 != password2:
            return apology("Passwords must match")

        # try creating the user
        try:
            hashed_password = generate_password_hash(password1)
            db.execute(
                "INSERT INTO users(username, hash) VALUES (?, ?)",
                username, hashed_password
            )
            return redirect("/")
        except ValueError:
            return apology(message="Username Taken")
    else:
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    user_id = session["user_id"]
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        # both fields entered
        if not shares or not symbol:
            return apology("All fields required")

        # share must be positive integer
        try:
            shares = int(shares)
        except ValueError:
            return apology("Shares must be positive")

        if shares <= 0:
            return apology("Shares must be positive")
        # make sure user has enough shares to sell
        current_shares = db.execute(
            """
            SELECT SUM(shares) AS total_shares FROM transactions
            WHERE user_id = ? AND symbol = ?
            """, user_id, symbol
        )[0]["total_shares"]

        if shares > current_shares:
            return apology("Insufficient shares to sell")
        # calculate the stock price
        price = lookup(symbol)["price"]
        total_price = price * shares

        # update database and calculations

        user_balance = db.execute(
            "SELECT cash FROM users WHERE id = ?", user_id
        )[0]["cash"]

        user_balance += total_price

        db.execute(
            "UPDATE users SET cash = ? WHERE id = ?", user_balance, user_id
        )

        db.execute("""
            INSERT INTO transactions (user_id, symbol, shares, price) VALUES (?,?,?,?)
                   """, user_id, symbol, -shares, price)
        flash("Sold")
        return redirect("/")

    else:
        # get all the symbols the user has
        owned_symbols = db.execute(
            "SELECT symbol FROM transactions WHERE user_id = ? GROUP BY symbol", user_id
        )
        return render_template("sell.html", owned_symbols=owned_symbols)


@app.route("/change_password", methods=["POST", "GET"])
@login_required
def change_password():
    """ allow user to change password """
    if request.method == "POST":
        user_id = session["user_id"]

        # get the old password decrypt it
        old_hashed_password = db.execute(
            "SELECT hash from users where id = ?", user_id
        )[0]["hash"]

        password1 = request.form.get("password1")
        password2 = request.form.get("password2")

        if not password1 or not password2:
            return apology("All fields required")

        old_password = check_password_hash(old_hashed_password, password1)

        if not old_password:
            return apology("Old and new password do not match")

        new_password = generate_password_hash(password2)

        db.execute("UPDATE users SET hash = ? WHERE id = ?", new_password, user_id)
        flash("Password Changed")
        return redirect("/")
    else:
        return render_template("change_p.html")
