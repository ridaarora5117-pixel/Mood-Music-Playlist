from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

def get_mood(energy, happiness):
    if energy < 0.3 and happiness < 0.3:
        return "Sad"
    elif happiness > 0.6 and energy < 0.8:
        return "Happy"
    elif energy > 0.8:
        return "Hype"
    else:
        return "Chill"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SONGS_FILE = os.path.join(BASE_DIR, "songs.json")

with open(SONGS_FILE, "r", encoding="utf-8") as f:
    songs = json.load(f)

@app.route("/get_songs", methods=["POST"])
def get_songs():
    data = request.get_json()
    mood = data.get("mood")
    playlist = data.get("playlist")

    results = []

    for song in songs:
        if (
            song["playlist"] == playlist and
            get_mood(song["Energy"], song["Happiness"]) == mood
        ):
            results.append({
                "title": song["Song"],
                "file": song["file"]
            })

    return jsonify({"songs": results})

if __name__ == "__main__":
    app.run(port=5000, debug=True)




if __name__ == "__main__":
    app.run(debug=True)
