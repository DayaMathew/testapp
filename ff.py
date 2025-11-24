from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("c.html")   # first page

@app.route("/second")
def second_page():
    return render_template("second.html")   # second page

if __name__ == "__main__":
    app.run(debug=True)
