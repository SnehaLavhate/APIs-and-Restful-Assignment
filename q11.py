#How do you structure a Flask app using Blueprints?
from flask import Blueprint 
home = Blueprint('home', __name__)
@home.route('/')
def index():
    return "Welcome to Home Page !"

from flask import Flask
app = Flask(__name__)
app.register_blueprint(home)

if __name__ == "__main__":
    app.run(debug = True)
