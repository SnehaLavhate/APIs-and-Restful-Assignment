#How do you return JSON responses in Flask?
from flask import Flask,jsonify
app = Flask(__name__)
@app.route('/api')
def api():
    data = {
        "name": "Sneha",
        "Age": 21,
        "Status": "Student"
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug = True)