
# from datetime import datetime

from flask import Flask,render_template
import random as rd

# my_year = datetime.now().year
app = Flask(__name__)
#
# @app.route("/")
# def home():
#     return render_template("index.html",year=my_year)
# @app.route("/about")
# def about():
#     return render_template("index.html")
# @app.route("/help")
# def helps():
#     return render_template("index.html")
# if __name__ == "__main__":
#     app.run(debug=True)
# #
# names = ["john","jonathan","james","jude"]
# winner = rd.choice(names)
# num = rd.randint(10000,30000)
# @app.route("/")
# def home():
#     return render_template("assignment.html",name=winner,num=num)
# @app.route("/greet/<name>/<int:age>")
# def greet(name , age):
#      return render_template("greet.html",name=name,age=age)

# def guess(num):
    # if comp == num:
    #     return f"<h1>You guessed  the correct number {comp}</h>"
    # elif comp < num:
    #     return f"<h1>you guessed higher {comp}</h>"
    # elif comp > num:
    #      return f"<h1>you guessed lower {comp}</h>"


# @app.route("/")
# def home():
#     return render_template("index1.html")

@app.route("/")
def home():
    return render_template("ruby.html")
@app.route("/action")
def action():
    return render_template("action.html")
@app.route("/mirror")
def empathy():
    return render_template("empathy.html")
@app.route("/uncoupled")
def uncoupled():
    return render_template("uncoupled.html")
@app.route("/perception")
def perception():
    return render_template("perception.html")
@app.route("/decades")
def decades():
    return render_template("decades.html")



if __name__ == "__main__":
     app.run(debug=True)





