"""
app.py
------
A small Flask application that renders the whole portfolio as a single
page, driven entirely by the data in content.py.

Run locally:
    python app.py

Then open http://localhost:5000
"""

import os

from flask import Flask, render_template, send_from_directory

import content

app = Flask(__name__)

RESUME_DIR = os.path.join(app.root_path, "static", "resume")
RESUME_FILENAME = "Zelio_Gerald_Njunchop_CV.pdf"


@app.route("/")
def index():
    return render_template(
        "index.html",
        site=content.SITE,
        hero=content.HERO,
        about=content.ABOUT,
        skills=content.SKILLS,
        flagship=content.FLAGSHIP_PROJECT,
        projects=content.SECONDARY_PROJECTS,
        experience=content.EXPERIENCE,
        education=content.EDUCATION,
        contact=content.CONTACT,
        year=2026,
    )


@app.route("/resume")
def resume():
    """Serve the CV as a downloadable file."""
    return send_from_directory(
        RESUME_DIR,
        RESUME_FILENAME,
        as_attachment=True,
        download_name=RESUME_FILENAME,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
