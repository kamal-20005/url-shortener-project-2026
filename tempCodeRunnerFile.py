from flask import Flask, request, redirect, render_template
import string
import random

app = Flask(__name__)

url_data = {}

@app.route("/", methods=["GET", "POST"])
def home():

    short_url = None

    if request.method == "POST":

        long_url = request.form["long_url"]

        code = ''.join(random.choices(
            string.ascii_letters + string.digits, k=6
        ))

        url_data[code] = long_url

        short_url = request.host_url + code

    return render_template("index.html", short_url=short_url)


@app.route("/<code>")
def redirect_url(code):

    if code in url_data:
        return redirect(url_data[code])

    return "URL Not Found", 404


if __name__ == "__main__":
    app.run()