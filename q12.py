 #How do you define a custom Jinja filter in Flask?
from flask import Flask, render_template
app = Flask(__name__)
def reverse_str(s):
    return s[ : :-1]
app.jinja_env.filters['reverse'] = reverse_str

@app.route('/')
def index():
    return render_template("index1.html", name = "Flask")