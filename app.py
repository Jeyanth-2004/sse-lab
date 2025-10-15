from flask import Flask, jsonify, request, render_template
import os, json, threading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

app = Flask(__name__, template_folder=TEMPLATES_DIR)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    print("Registered routes:", app.url_map)
    app.run(host="0.0.0.0", port=5000, debug=True)
