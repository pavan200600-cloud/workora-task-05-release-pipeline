import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.environ.get("APP_VERSION", "dev")

@app.get("/")
def home():
    return jsonify(
        app="Workora Task 5 - Release Pipeline App",
        message="Released with GitHub Actions to GitHub Container Registry - v1.2.0 update",
        version=APP_VERSION,
    )

@app.get("/version")
def version():
    return jsonify(version=APP_VERSION)

@app.get("/health")
def health():
    return jsonify(status="ok", version=APP_VERSION)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)