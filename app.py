from flask import Flask, render_template, request
from model import rewrite_comment

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    output = {}

    if request.method == "POST":
        comment = request.form["comment"]

        output["polite"] = rewrite_comment(comment, "polite")
        output["witty"] = rewrite_comment(comment, "witty")
        output["professional"] = rewrite_comment(comment, "professional")
        output["roast"] = rewrite_comment(comment, "roast")

    return render_template("index.html", output=output)

if __name__ == "__main__":
    app.run(debug=True)