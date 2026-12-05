# Zelio Gerald Njunchop — AI/ML Portfolio

A single-page, Python-first developer portfolio built with **Flask + Jinja2**,
no JS framework, no build step. All copy lives in one Python file
(`content.py`), so updating a bio line, adding a project, or swapping a
skill is a plain data edit — no HTML hunting required.

Built following the phased plan in `PORTFOLIO_README.md`.

## Stack

- **Python 3 / Flask** — serves the single page and the CV download
- **Jinja2** — templating (`templates/index.html`)
- **Plain CSS** — responsive, dark theme with a green accent
  (`static/css/style.css`)
- **Pillow** (dev-only) — generates placeholder project cover art
  (`scripts/generate_assets.py`) until real screenshots/GIFs replace them

## Project layout

```
app.py                  Flask app: routes "/" and "/resume"
content.py              All portfolio copy & data (bio, skills, projects, contact)
templates/index.html    The single page, rendered from content.py
static/css/style.css    All styling, mobile-first & responsive
static/js/script.js     Mobile nav toggle (progressive enhancement only)
static/img/             Project cover images (generated placeholders for now)
static/resume/          Downloadable CV (PDF)
scripts/generate_assets.py  Regenerate placeholder cover art with Pillow
requirements.txt        Runtime deps (Flask, gunicorn)
requirements-dev.txt    + Pillow, for regenerating assets
Procfile                `web: gunicorn app:app` for PaaS deploys
```

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
# -> http://localhost:5000
```

## Regenerate placeholder project images

```bash
pip install -r requirements-dev.txt
python scripts/generate_assets.py
```

## Deploy

Any Python-friendly host works (Render, Railway, Fly.io, a plain VPS, etc.).
The app is a standard WSGI app exposed as `app:app`, and a `Procfile` is
included for platforms that read one:

```bash
pip install -r requirements.txt
gunicorn app:app
```

Put it behind the platform's default HTTPS/custom-domain support (every
mainstream host above provides this out of the box) — no extra server
config is needed from this repo.

## Editing content

Everything content-wise lives in `content.py`:

- `SITE`, `HERO`, `ABOUT` — intro/bio copy
- `SKILLS` — the AI/ML skills stack, grouped by category
- `FLAGSHIP_PROJECT` — the Plant Disease Detection System writeup (problem,
  approach, pipeline, challenges, results, links)
- `SECONDARY_PROJECTS` — the 3–5 supporting projects
- `EXPERIENCE` / `EDUCATION` — work history and schooling
- `CONTACT` — email, GitHub, LinkedIn, location, resume path

Two fields are intentionally left as `None` / placeholder links until
they exist for real, per the open questions in `PORTFOLIO_README.md`:

- `FLAGSHIP_PROJECT["demo_url"]` — set this once a live Streamlit/Gradio/
  Flask demo of the plant disease detector is hosted somewhere.
- `*_project["repo_url"]` entries — currently point at the GitHub profile;
  swap in the exact repo URL for each project once confirmed.

## Status against `PORTFOLIO_README.md`

- [x] Phase 1 — Foundation (bio, links, skills, CV asset)
- [x] Phase 2 — Flagship project fully documented
- [x] Phase 3 — Secondary projects documented
- [x] Phase 4 — Site assembled, responsive
- [ ] Phase 5 — Deploy to a live host + custom domain (deploy-ready; needs
      hosting credentials to go live)
- [ ] Phase 6 — Nice-to-haves (blog post, open-source contributions,
      certifications)
