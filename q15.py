#How do you capture URL parameters in Flask?
from flask import Flask
app = Flask(__name__)
@app.route('/user/<usernaeme>')
def show_user(username):
    return f"Hello, {username}"