#How do you handle errors in Flask (e.g., 404)?
from flask import Flask,render_template
app = Flask(__name__)
@app.route('/')
def home():
    return "Welcome to the homepage!"

@app.errorhandler(404)
def page_not_found():
    return render_template('404.html'),404

if __name__ == "__main__":
    app.run(debug = True)