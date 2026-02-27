from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

movies = [
    {"id": 1, "name": "DevOps War", "video": "sample.mp4"},
    {"id": 2, "name": "Cloud Rising", "video": "sample.mp4"}
]

@app.route("/movies")
def get_movies():
    return jsonify(movies)

@app.route("/videos/<filename>")
def get_video(filename):
    return send_from_directory("static/videos", filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001)
