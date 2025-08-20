#How can you redirect with query parameters in Flask?
from flask import Flask, redirect,url_for,request
app = Flask(__name__)
@app.route('/')
def home():
    return redirect(url_for('search',q='flask'))
@app.route('/search')
def search():
    query = request.args.get('q')
    return f"Search results for : {query}"
if __name__ == '__main__':
    app.run(debug = True)