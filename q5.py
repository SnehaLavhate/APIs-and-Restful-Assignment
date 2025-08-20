#How can you generate URLs for routes in Flask using url_for?
from flask import Flask , url_for
app = Flask(__name__)
@app.route('/')
def home():
    return "This is my Home Page"
@app.route('/about')
def about():
    return "This about my Website !"
@app.route('/link')
def link():
    return f"Go to About Page : {url_for('about')}"
if __name__ == '__main__':
    app.run(debug=True)