from flask import Flask
import os, socket

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")

@app.route("/")
def home():
    # shows which pod answered, so you can watch the load balancing
    return f"<h1>Madan's EKS lab</h1><p>version: {VERSION}</p><p>pod: {socket.gethostname()}</p>"

@app.route("/health")
def health():
    # readiness/liveness probes will call this
    return "ok", 200