 #How can you validate form data in Flask?
from flask import Flask,render_template_string,request

app = Flask(__name__)
form_html = """
<form methods = "POST">
Username: <input type="text" name="username"><br>
Age: <input type="number" name="age"><br>
<input type="submit">
</form>
{% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        age = request.form.get("age")

        if not username:
            error = "Username is required"
        elif not age or not age.isdigit() or int(age) < 18:
            error = "Age must be a number and at least 18"

        else:
            return f"Welcome {username}, Age {age}"

    return render_template_string(form_html, error=error)

if __name__ == "__main__":
    app.run(debug=True)