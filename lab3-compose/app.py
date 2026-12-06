import json
import os
import socket
from datetime import datetime

import redis
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

APP_TITLE = os.getenv("APP_TITLE", "DevOps Passport")
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

SUPERPOWERS = [
    "Bug Hunter 🐛",
    "Automation Wizard 🧙",
    "Breaker of Production 💥",
    "Coffee Converter ☕",
    "Documentation Hero 📚",
]


def clean(value, limit):
    return (value or "").strip()[:limit]


def all_entries():
    return [json.loads(item) for item in r.lrange("entries", 0, -1)]


@app.route("/")
def index():
    try:
        count = r.llen("entries")
    except redis.exceptions.ConnectionError:
        return "Database is still starting. Refresh in a few seconds.", 503
    return render_template(
        "index.html", title=APP_TITLE, superpowers=SUPERPOWERS,
        count=count, host=socket.gethostname(),
    )


@app.route("/register", methods=["POST"])
def register():
    name = clean(request.form.get("name"), 40)
    if not name:
        return redirect(url_for("index"))
    superpower = request.form.get("superpower")
    if superpower not in SUPERPOWERS:
        superpower = SUPERPOWERS[0]
    try:
        confidence = min(5, max(1, int(request.form.get("confidence", 1))))
    except ValueError:
        confidence = 1
    entry = {
        "name": name,
        "team": clean(request.form.get("team"), 40),
        "superpower": superpower,
        "confidence": confidence,
        "fun_fact": clean(request.form.get("fun_fact"), 120),
        "time": datetime.now().strftime("%H:%M:%S"),
    }
    r.rpush("entries", json.dumps(entry))
    return redirect(url_for("welcome", idx=r.llen("entries") - 1))


@app.route("/welcome/<int:idx>")
def welcome(idx):
    raw = r.lindex("entries", idx)
    if raw is None:
        return redirect(url_for("index"))
    return render_template(
        "welcome.html", title=APP_TITLE, me=json.loads(raw),
        entries=all_entries(), host=socket.gethostname(),
    )


@app.route("/wall")
def wall():
    return render_template(
        "wall.html", title=APP_TITLE, entries=all_entries(), host=socket.gethostname()
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
