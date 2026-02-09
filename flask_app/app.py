from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/dashboard/<name>")
def dashboard(name):
    items = ["Apple","Orange","Banana","Pomegranate", "Guava"]
    return render_template("dashboard.html", name=name,data=items)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
    
