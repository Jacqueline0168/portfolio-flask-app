from flask import Flask, render_template, request

app = Flask(__name__)

comments = [
    {"name": "Admin", "text": "Welcome to my portfolio website!"}
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/comments", methods=["GET", "POST"])
def comments_page():
    if request.method == "POST":
        name = request.form.get("name")
        text = request.form.get("text")
        comments.append({"name": name, "text": text})
    return render_template("comments.html", comments=comments)

if __name__ == "__main__":
    app.run(debug=True)
