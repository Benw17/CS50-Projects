from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/rooms")
def rooms():
    return render_template('rooms.html')

@app.route("/support")
def support():
    return render_template('support.html')
