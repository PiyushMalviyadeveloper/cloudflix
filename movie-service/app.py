from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/movies")
def movies():
    return jsonify([
        {"id": 1, "name": "DevOps War"},
        {"id": 2, "name": "Cloud Rising"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
