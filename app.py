from flask import Flask, request, render_template, redirect, url_for
import random, string

app = Flask(__name__)

url_database = {}
short_url = None

def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))


@app.route("/", methods=["GET", "POST"])
def home():
    global short_url

    if request.method == "POST":
        long_url = request.form["long_url"]
        code = generate_short_code()
        url_database[code] = long_url
        short_url = request.host_url + code
        return redirect(url_for("home"))   # 🔥 POST → GET

    temp = short_url
    short_url = None     # refresh ke baad remove
    return render_template("index.html", short_url=temp)


@app.route("/<code>")
def redirect_url(code):
    if code in url_database:
        return redirect(url_database[code])
    return "Invalid short URL"


if __name__ == "__main__":
    app.run(debug=True)
