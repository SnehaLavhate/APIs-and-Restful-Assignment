#4. How do you render HTML templates in Flask?
from flask import Flask, render_template,request
app = Flask(__name__)
@app.route('/', methods = ['GET','POST'])
def home():
    if request.form == 'POST':
        return render_template('index.html')
    return render_template('index.html')
if __name__=="__main__":
    app.run(debug = True)
