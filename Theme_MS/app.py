from flask import Flask, jsonify, request

app = Flask(__name__)

# These are the valid difficulty themes the service can return.
THEMES = {
    "easy": {
        "difficulty": "easy",
        "theme": "Color in Training",
        "enemy_hp": 80,
        "enemy_damage": 10,
        "description": "A beginner-friendly battle with low enemy damage and easy for players to learn the game.",
    },
    "normal": {
        "difficulty": "normal",
        "theme": "Elemental Arena",
        "enemy_hp": 100,
        "enemy_damage": 15,
        "description": "THE balanced battle for standard play.",
    },
    "hard": {
        "difficulty": "hard",
        "theme": "Prismweave",
        "enemy_hp": 140,
        "enemy_damage": 25,
        "description": "A difficult battle with stronger enemies where correct strategy is required for success.",
    },
}


@app.route("/theme", methods=["POST"])
def get_theme():
    # Get the JSON data sent by the client.
    data = request.get_json()

    # Make sure the request included JSON with a difficulty field.
    if not data or "difficulty" not in data:
        return jsonify({"error": "Missing difficulty. Use easy, normal, or hard."}), 400

    difficulty = data["difficulty"]

    # Make sure the difficulty is one of the valid choices.
    if difficulty not in THEMES:
        return jsonify({"error": "Invalid difficulty. Use easy, normal, or hard."}), 400

    # Return the matching theme as JSON.
    return jsonify(THEMES[difficulty])


if __name__ == "__main__":
    # Run this microservice on port 5001.
    app.run(host="0.0.0.0", port=5001, debug=True)
