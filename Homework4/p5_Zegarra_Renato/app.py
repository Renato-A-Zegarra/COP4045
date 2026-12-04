"""Run a basic Flask comment board."""

import csv
import os
import secrets
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock

from flask import Flask, redirect, render_template, request, session, url_for
from werkzeug.wrappers import Response

app = Flask(__name__)
CSV_PATH = Path(__file__).resolve().with_name("comments.csv")
CSV_FIELDS = ("name", "comment", "hashtags", "submitted_at")
csv_lock = Lock()


def load_secret_key() -> str:
    """Load the configured key or reuse a key saved for this installation."""
    configured_key = os.environ.get("FLASK_SECRET_KEY")
    if configured_key:
        return configured_key

    instance_dir = Path(app.instance_path)
    instance_dir.mkdir(exist_ok=True)
    key_path = instance_dir / "secret_key"
    try:
        # Exclusive creation keeps an existing session key from being overwritten.
        with key_path.open("x", encoding="utf-8") as key_file:
            key = secrets.token_hex(32)
            key_file.write(key)
            return key
    except FileExistsError:
        return key_path.read_text(encoding="utf-8").strip()


app.secret_key = load_secret_key()


def save_comment(name: str, comment: str, hashtags: str) -> None:
    """Append one comment with its UTC submission timestamp."""
    submitted_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    # The lock keeps Flask's request threads from reading or writing partial rows.
    with csv_lock, CSV_PATH.open("a", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        if csv_file.tell() == 0:
            writer.writerow(CSV_FIELDS)
        writer.writerow((name, comment, hashtags, submitted_at))


def read_comments() -> list[dict[str, str]]:
    """Read saved comments in submission order, starting with an empty board."""
    try:
        with csv_lock, CSV_PATH.open(encoding="utf-8", newline="") as csv_file:
            return list(csv.DictReader(csv_file))
    except FileNotFoundError:
        return []


@app.route("/", methods=["GET", "POST"])
def index() -> str | Response:
    """Show the form and saved comments, or save a valid submission."""
    name: str = session.get("name", "")
    comment = ""
    hashtags = ""
    error = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        comment = request.form.get("comment", "").strip()
        hashtags = request.form.get("hashtags", "").strip()

        if not name or not comment:
            error = "Please enter your name and a comment."
        else:
            save_comment(name, comment, hashtags)
            # Flask remembers the name in a signed session cookie.
            session["name"] = name
            # Refreshing the page after this redirect will repeat only the GET.
            return redirect(url_for("index"), code=303)

    return render_template(
        "index.html",
        name=name,
        comment=comment,
        hashtags=hashtags,
        error=error,
        comments=read_comments(),
    )


@app.route("/search")
def search() -> str:
    """Find saved comments containing the query in their text or hashtags."""
    query = request.args.get("q", "").strip()
    search_text = query.casefold()
    matches: list[dict[str, str]] = []

    if search_text:
        matches = [
            entry
            for entry in read_comments()
            if search_text in entry["comment"].casefold()
            or search_text in entry["hashtags"].casefold()
        ]

    return render_template("search.html", query=query, comments=matches)


if __name__ == "__main__":
    app.run()
