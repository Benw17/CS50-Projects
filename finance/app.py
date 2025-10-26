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

    db.execute("DELETE FROM owner WHERE shares = 0 AND user_id = ?", session["user_id"])

    portfolio = db.execute("SELECT * FROM owner WHERE user_id = ?", session["user_id"])

    cash = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])

    symbolValue = {}
    sharesValue = {}
    portfolioValue = 0

    for row in portfolio:

        symbol_data = lookup(row["symbol"])

        if symbol_data:
            shares = row["shares"]
            symbol = symbol_data["symbol"]
            price = symbol_data["price"]
            symbolValue[symbol] = price
            sharesValue[symbol] = price * shares
            portfolioValue += price * shares

    portfolioValue += cash[0]["cash"]
    return render_template("index.html",
                           portfolio=portfolio,
                           symbolValue=symbolValue,
                           sharesValue=sharesValue,
                           portfolioValue=portfolioValue,
                           cash=cash)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == ("POST"):
        symbol = lookup(request.form["symbol"])

        if not request.form["shares"].isnumeric():
            return apology("Incorrect number of shares", 400)
        cashList = db.execute("SELECT cash FROM users WHERE id = ? ", session["user_id"])

        # Check that the symbol is valid and that the user is trying to purchase a valid number of shares.
        if symbol is None or int(request.form["shares"]) < 1:
            return apology("That symbol does not exist or you did not enter a valid number of shares.", 400)

        # Check the user has enough money to purchase the shares.
        elif cashList[0]["cash"] - (symbol["price"] * int(request.form["shares"])) < 0:
            return apology("You have insuffient funds to complete this transaction!", 400)

        # Add the user ID, Stock Symbol, Price of stock at the time, the Time and the date to the History Table inside finance.db
        else:
            db.execute("INSERT INTO history (id, symbol, price, shares, time, date, action) VALUES (?, ?, ?, ?, CURRENT_TIME, CURRENT_DATE, 'PURCHASE')",
                       session["user_id"],
                       request.form["symbol"],
                       symbol["price"],
                       request.form["shares"])

            rows = db.execute("SELECT * FROM owner WHERE user_id = ? AND symbol = ?",
                              session["user_id"],
                              request.form["symbol"])

            if len(rows) == 0:
                db.execute("INSERT INTO owner (user_id, symbol, shares) VALUES (?, ?, ?)",
                           session["user_id"],
                           request.form["symbol"],
                           request.form["shares"])
            else:
                db.execute("UPDATE owner SET shares = shares + ? WHERE user_id = ? AND symbol = ?",
                           request.form["shares"],
                           session["user_id"],
                           request.form["symbol"])

            db.execute("UPDATE users SET cash = cash - (? * ?)",
                       symbol["price"],
                       request.form["shares"])

            return redirect("/")
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    query_history = db.execute("SELECT * FROM history WHERE id = ?", session["user_id"])

    return render_template("history.html", query_history=query_history)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 400)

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

        if request.form["symbol"] and request.form["symbol"].isalnum() and len(request.form["symbol"]) <= 5:
            tickerdata = lookup(request.form["symbol"])

            if tickerdata == None:
                return apology("There was an error, check that you input the right code", 400)
            else:
                return render_template("quoted.html", tickerdata=tickerdata)
        else:
            return apology("Invalid Ticker", 400)
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":

        if request.form["password"] != request.form["confirmation"]:
            return apology("Error Passwords do not match.", 400)

        if not request.form["password"] or not request.form["username"]:
            return apology("You have not entered a valid username and password", 400)

        if db.execute(
                "SELECT * FROM users WHERE username = ?", request.form["username"]):
            return apology("That username already exists.", 400)

        else:
            db.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                request.form["username"],
                generate_password_hash(request.form["password"]))

            return redirect("/")
    else:
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""

    if request.method == "POST":

        if request.form["shares"] and request.form["symbol"] and request.form["shares"].isnumeric():

            # Check the symbol is valid and the number of shares is possible.
            # Possibly suseptable to a SQL injection attack, investigate further TODO

            userPortfolio = db.execute(
                "SELECT * FROM owner WHERE user_id = ? AND shares > 0 AND symbol = ?", session["user_id"], request.form["symbol"])

            if userPortfolio != None:

                if int(userPortfolio[0]["shares"]) - int(request.form["shares"]) > 0:

                    # Need to subtract the shares from the owner table and add cash to the user table.
                    db.execute("UPDATE owner SET shares = ? WHERE user_id = ? AND symbol = ?",
                               int(userPortfolio[0]["shares"]) - int(request.form["shares"]),
                               session["user_id"],
                               request.form["symbol"])

                    currentCash = db.execute(
                        "SELECT * FROM users WHERE id = ?", session["user_id"])

                    stockPrice = lookup(request.form["symbol"])
                    db.execute("UPDATE users SET cash = ? WHERE id = ?",
                               currentCash[0]["cash"] +
                               (stockPrice["price"] * int(request.form["shares"])),
                               session["user_id"])

                    # Need to add to the history table the data of the transaction.
                    db.execute("INSERT INTO history (id, symbol, price, shares, time, date, action) VALUES (?, ?, ?, ?, CURRENT_TIME, CURRENT_DATE, 'SOLD')",
                               session["user_id"],
                               request.form["symbol"],
                               stockPrice["price"],
                               request.form["shares"])

                    return redirect("/")

                return apology("You do not own enough of those shares!", 400)

            return apology("You do not own enough of those shares!", 400)

    else:
        stocks = db.execute("SELECT * FROM owner WHERE user_id = ?", session["user_id"])

        if stocks:
            return render_template("sell.html", stocks=stocks)
        else:
            return render_template("sell.html")


@app.route("/addcash", methods=["GET", "POST"])
@login_required
def add_cash():
    """ Add Cash to the balance """

    if request.method == "POST":
        # Check for numeric input.
        if request.form["cash"].isnumeric():

            currentCash = db.execute(
                "SELECT cash FROM users WHERE id = ?", session["user_id"])

            db.execute(
                "UPDATE users SET cash = ?",
                currentCash[0]["cash"] + int(request.form["cash"]))

            return redirect("/")

        else:
            return apology("You have not inputed a valid amount!", 403)
    else:
        return render_template("add_cash.html")
