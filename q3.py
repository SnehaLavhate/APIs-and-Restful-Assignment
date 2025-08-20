#3.  How do you define different routes with different HTTP methods in Flask?
from flask import Flask 
app = Flask(__name__)
@app.route('/')
def home():
    return "Welcome to Our Website!"

@app.route('/about')
def about():
    return "This is about our website .. you can go ahead and read the further details..."

if __name__ == "__main__":
    app.run(debug = True)