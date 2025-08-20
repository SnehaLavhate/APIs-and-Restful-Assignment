#1. How do you create a basic Flask application?
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "HELLO WORLD!"
if __name__ == "__main__":
    app.run(debug = True)