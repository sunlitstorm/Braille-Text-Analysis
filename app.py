
from flask import Flask, jsonify, request, send_from_directory

from braille.translator import translate_text

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.route("/script.js")
def javascript():
    return send_from_directory(app.root_path, "script.js")


@app.route("/style.css")
def stylesheet():
    return send_from_directory(app.root_path, "style.css")


@app.route("/api/translate", methods=["POST"])
def translate():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("text"), str):
        return jsonify({"error": "Please provide text to translate."}), 400

    try:
        translated = translate_text(data["text"])

        return jsonify({
            "input": data["text"],
            "cells": translated,
            "cell_count": sum(cell is not None for cell in translated)
        })

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
