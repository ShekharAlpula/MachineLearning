from flask import Flask, render_template, render_template_string, request

# HTML form (could also be a separate .html file)
form_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Form</title>
</head>
<body>
    <form method="POST" action="/form">
        <label for="name">Name:</label>
        <input type="text" id="name" name="name">
        <input type="submit" value="Submit">
    </form>
</body>
</html>
"""
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<h2>Welcome to home page</h2>"

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route('/form', methods=['GET', 'POST'])
def form():
    print(f"CK1 {request.method}")
    if request.method  == 'POST':
        name = request.form.get("name")
        return f"Hello {name}"
    return render_template_string(form_html)

            
if __name__ == '__main__':
    app.run(debug=True)