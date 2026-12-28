import json
import os

from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(os.path.dirname(BASE_DIR), "frontend")

from agent import generate_ideas, read_input, save_outputs

app = Flask(__name__)

LOCAL_FRONTEND_ORIGINS = {"http://127.0.0.1:5500", "http://localhost:5500"}


@app.after_request
def allow_local_frontend(response):
    origin = request.headers.get("Origin")
    if origin in LOCAL_FRONTEND_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers.add("Vary", "Origin")
    return response


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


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
        with open(os.path.join(BASE_DIR, "ideas.json"), "r", encoding="utf-8") as f:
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
    path = os.path.join(BASE_DIR, name)
    if not os.path.isfile(path):
        return jsonify({"error": "Generate ideas before downloading."}), 404
    return send_from_directory(BASE_DIR, name, as_attachment=True)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
