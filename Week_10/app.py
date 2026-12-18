import json
import os
from pathlib import Path
from flask import Flask, jsonify, request, send_file

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, static_folder="static")


@app.get("/")
def index():
    html_path = BASE_DIR / "static" / "index.html"
    if not html_path.exists():
        html_path = BASE_DIR / "index.html"
    return send_file(html_path)


@app.post("/api/log-upload")
def log_upload():
    payload = request.get_json(silent=True) or {}
    bucket = payload.get("bucket", os.getenv("S3_BUCKET", "default-bucket"))
    key = payload.get("key", "")
    event = {
        "eventName": "ObjectCreated:Put",
        "bucket": bucket,
        "key": key,
    }
    print(json.dumps(event), flush=True)
    return jsonify({"status": "logged", "record": event}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)