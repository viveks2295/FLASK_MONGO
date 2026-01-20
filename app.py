import os
from flask import Flask, render_template, request
from pymongo import MongoClient

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

client = MongoClient(
    "mongodb+srv://jii088879_db_user:Singhjii%402295@cluster0.gubf2c7.mongodb.net/?appName=Cluster0"
)

db = client["test_db"]
collection = db["test_collection"]

@app.route("/", methods=["GET", "POST"])
def form():
    error = ""

    if request.method == "POST":
        try:
            name = request.form.get("name")
            age = request.form.get("age")

            collection.insert_one({
                "name": name,
                "age": age
            })

            return render_template("success.html")

        except Exception as e:
            error = str(e)

    return render_template("form.html", error=error)

if __name__ == "__main__":
    app.run(port=5000, debug=True)