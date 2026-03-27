# import necessary libraries
from flask import Flask, render_template

# create instance of Flask app
app = Flask(__name__)


# create route that renders index.html template
@app.route("/")
def index():
    movie_list = ["Matrix", "Fast and Furious", "Black Panthers", "Batman", "Fire"]
    return render_template("index.html", list=movie_list)

if __name__ == "__main__":
    app.run(debug=True)
