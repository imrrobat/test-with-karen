from gheymat.crypto import get_price
from flask import Flask, render_template
import datetime

app = Flask(__name__)


@app.route("/")
def home_view():
    now = datetime.datetime.now()
    btc_price = get_price("btc")
    return render_template("home.html", now=now, btc_price=btc_price)


@app.route("/about")
def about_view():
    programmer_name = "karen"
    return render_template("about.html", name=programmer_name)


@app.route("/test")
def test_view():
    return "hii!"


app.run(debug=True)
