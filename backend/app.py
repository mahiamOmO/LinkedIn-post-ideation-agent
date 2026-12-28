import json
import os

from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)  # agent.py reads/writes files relative to this folder

from agent import generate_ideas, read_input, save_outputs

app = Flask(__name__)


@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/api/input")
def get_input():
    """Pre-fill the form from input.txt."""
    try:
        return jsonify({"text": read_input()})
    except FileNotFoundError:
        return jsonify({"text": ""})


@app.get("/api/ideas")
def get_ideas():
    """Return the last generated ideas."""
    try:
        with open("ideas.json", "r", encoding="utf-8") as f:
            return jsonify(json.load(f))
    except (FileNotFoundError, json.JSONDecodeError):
        return jsonify({"ideas": []})


@app.post("/api/generate")
def generate():
    body = request.get_json(silent=True) or {}
    prompt = str(body.get("prompt", "")).strip()

    if not prompt:
        return jsonify({"error": "Topic likhun."}), 400

    try:
        data = generate_ideas(prompt)

        # Make sure every idea has all fields before saving
        ideas = [
            {
                "title": str(i.get("title", "")),
                "hook": str(i.get("hook", "")),
                "core_message": str(i.get("core_message", "")),
                "cta": str(i.get("cta", "")),
                "hashtags": [str(t) for t in i.get("hashtags") or []],
            }
            for i in data["ideas"]
        ]
        data = {"ideas": ideas}
        save_outputs(data)
    except Exception as e:
        app.logger.exception("Generation failed")
        return jsonify({"error": f"Generate kora jayni: {e}"}), 500

    return jsonify(data)


@app.get("/download/<name>")
def download(name):
    if name not in ("ideas.json", "ideas.txt"):
        return jsonify({"error": "Not found"}), 404
    return send_from_directory(BASE_DIR, name, as_attachment=True)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
