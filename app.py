"""Minimal Flask server exposing GET /jobs and the mobile-first fresher feed."""
import os
from flask import Flask, jsonify, request, send_from_directory
from jobfeed.feed import load, search

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "jobs.json")

app = Flask(__name__)


@app.get("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/data/<path:filename>")
def data_files(filename):
    return send_from_directory(os.path.join(BASE_DIR, "data"), filename)


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    role_contains = request.args.get("q") or request.args.get("role_contains")
    fresher_raw = request.args.get("fresher_only", "true").strip().lower()
    fresher_only = fresher_raw not in ("0", "false", "no")

    jobs = load(DATA_PATH)
    results = search(
        jobs,
        city=city,
        role_contains=role_contains,
        fresher_only=fresher_only,
    )
    return jsonify(results)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=False)
