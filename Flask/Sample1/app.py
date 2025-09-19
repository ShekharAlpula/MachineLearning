from flask import Flask

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to my Flask. This is fantastic"

@app.route("/index")
def welcome_index():
    return "Welcome to index page"

if __name__ == '__main__':
    app.run(debug=True)