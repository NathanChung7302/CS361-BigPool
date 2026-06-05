import json
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# This file stores saved palettes locally.
PALETTE_FILE = "saved_palettes.json"


def load_palettes():
    # If the file does not exist yet, start with an empty list.
    if not os.path.exists(PALETTE_FILE):
        return []

    # Read the saved palettes from the JSON file.
    with open(PALETTE_FILE, "r") as file:
        return json.load(file)


def save_palettes(palettes):
    # Write the full palette list back to the JSON file.
    with open(PALETTE_FILE, "w") as file:
        json.dump(palettes, file, indent=4)


@app.route("/save-palette", methods=["POST"])
def save_palette():
    # Get the JSON data sent by the client.
    data = request.get_json()

    # Make sure JSON data was sent.
    if not data:
        return jsonify({"error": "Missing JSON data."}), 400

    name = data.get("name")
    colors = data.get("colors")

    # Make sure name exists and is not empty.
    if not name or not isinstance(name, str) or name.strip() == "":
        return jsonify({"error": "Name is required and cannot be empty."}), 400

    # Make sure colors exists and is a non-empty list of strings.
    if not colors or not isinstance(colors, list):
        return jsonify({"error": "Colors must be a non-empty list of strings."}), 400

    for color in colors:
        if not isinstance(color, str):
            return jsonify({"error": "Each color must be a string."}), 400

    palette = {
        "name": name.strip(),
        "colors": colors,
    }

    # Load current palettes, add the new one, and save them.
    palettes = load_palettes()
    palettes.append(palette)
    save_palettes(palettes)

    return jsonify({
        "message": "Palette saved successfully.",
        "palette": palette,
    })


@app.route("/palettes", methods=["GET"])
def get_palettes():
    # Return all saved palettes.
    palettes = load_palettes()
    return jsonify({"palettes": palettes})


if __name__ == "__main__":
    # Run this microservice on port 5002.
    app.run(host="0.0.0.0", port=5002, debug=True)
