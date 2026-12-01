# Validation Report — 2026-12-01

Every result below was produced by running the command in this environment on 2026-12-01. Nothing is inferred from earlier logs.

**Environment:** Windows 11 · Node.js 24.21.0 / npm · Python 3.14.3 and 3.13.1 · uv 0.13.6 · Microsoft Edge (headless) and the Claude desktop browser pane · PostgreSQL 18.7 via the `embedded-postgres` npm package · MongoDB via `mongodb-memory-server` (in-memory) · Docker engine **not running**.

The temporary database servers, virtual environment and test harness lived outside the repository and are not part of the deliverable.

## Summary

| Area | Result |
|---|---|
| JavaScript syntax (`node --check`, 36 files) | 36 / 36 pass |
| Python syntax (`py_compile`, 47 files) | 47 / 47 pass |
| `npm ci` + `npm audit --omit=dev`, 11 Node projects | All install; **0 vulnerabilities** after `npm audit fix` (3 projects had 2–3 before) |
| My Notes — automated tests | **17 / 17 pass** |
| My Notes — real PostgreSQL 18 | Create, read, update, delete and all error paths pass |
| Experiment 15 Django | check OK · no missing migrations · **14 / 14 tests** on Python 3.14 and 3.13 |
| Lecture 26 Django | check OK · no missing migrations · **19 / 19 tests** on Python 3.14 and 3.13 |
| Lecture 5 FastAPI (pytest) | **6 passed** |
| Lecture 19 FastAPI (pytest) | **8 passed** |
| Experiments 05, 07–08, 12A, 12B, 13A, 13B | Run for real; outputs regenerated |
| Lecture apps (3, 4, 8, 15, 25, 37–39, Express.js Task) | All routes respond as documented |
| SQL scripts (Lecture 14, Assignment II) | Execute on PostgreSQL 18 without errors |
| Docs: relative links | **85 broken → 0** (299 checked) |
| Docs: unrendered Markdown images in reports | **44 → 0** |
| Docs build reproducible (`build_docs.py --check`) | Up to date |
| Homepage under `file://` and HTTP, desktop and mobile | Renders; search and filters work; no broken images; no horizontal overflow at 375 px |

## 1. Syntax

```bash
find . -path '*/node_modules' -prune -o \( -name '*.js' -o -name '*.mjs' \) -print0 | xargs -0 -n1 node --check
find . -path '*/node_modules' -prune -o -name '*.py' -print0 | xargs -0 -n1 python -m py_compile
```
Result: 36 JavaScript files and 47 Python files, 0 failures.

## 2. Node.js dependencies

`npm ci --no-audit` then `npm audit --omit=dev` in each folder that has a `package.json`.

| Project | Before | After |
|---|---|---|
| lab/Experiment-12-Node-Express-EJS | 2 (1 moderate, 1 high: body-parser, qs) | 0 |
| lab/Experiment-12B-Sessions-Cookies | 2 (1 moderate, 1 high) | 0 |
| lab/Experiment-13A-Mongoose | 3 (1 moderate, 2 high: body-parser, mongoose, qs) | 0 |
| lab/Experiment-13B-Mongo-Todo-JWT, lab/MyNotes, theory/Express.js Task, Lectures 3, 8, 15, 25 | 0 | 0 |
| Lecture 37–39 express-app | no lockfile | lockfile generated, 0 |

Fixed with `npm audit fix` (no `--force`, no major-version upgrades).

## 3. My Notes (`lab/MyNotes`)

### 3a. Automated tests — `npm test`

```
✔ GET / shows the empty state
✔ static stylesheet is served
✔ GET /notes/new renders the form
✔ create: valid note is saved and redirects home
✔ create: empty category defaults to General
✔ read: saved notes appear on the home page
✔ create: missing title or content returns 400 without crashing
✔ create: missing category does not crash (regression for .trim() on undefined)
✔ create: array-valued fields are rejected with 400
✔ create: over-long title and category return 400
✔ edit: form loads with the saved values
✔ update: valid change is saved
✔ update: invalid input returns 400 and keeps the note
✔ delete: note is removed
✔ unknown or malformed ids return 404
✔ database failure returns 500 instead of crashing
✔ unknown routes return 404
ℹ tests 17  ℹ pass 17  ℹ fail 0
```
The tests use pg-mem (an in-memory PostgreSQL emulator) loaded with `schema.sql`.

### 3b. End to end against a real PostgreSQL 18 server

Steps: start PostgreSQL → `.env` pointing at it → `npm run db:init` ("notes table is ready") → `npm start` ("Server running at http://localhost:3055") → requests with curl:

```
GET / -> 200
GET /style.css -> 200
GET /notes/new -> 200
POST /notes (valid) -> 302 /
POST /notes (no category) -> 302 /
POST /notes (missing fields) -> 400
POST /notes (blank title) -> 400
POST /notes (151-char title) -> 400
GET / note count text -> 2 notes
GET /notes/2/edit -> 200
POST /notes/2/edit (valid) -> 302 /
POST /notes/2/edit (invalid) -> 400
GET /notes/abc/edit -> 404
GET /notes/999999/edit -> 404
POST /notes/999999/delete -> 404
POST /notes/2/delete -> 302 /
GET / note count text -> 1 notes
DB rows: [{"id":1,"title":"Backend Exam","category":"Study"}]
```
EJS rendering and the stylesheet were also checked visually (`lab/MyNotes/screenshot/`). The temporary `.env` was deleted afterwards.

**Not verified:** behaviour against PostgreSQL versions other than 18, or a remote/hosted database.

## 4. Django

Run with uv against the committed `uv.lock` (`uv sync --locked`), for each project on Python 3.14.3 and 3.13.1:

```bash
DJANGO_DEBUG=True uv run python manage.py check
DJANGO_DEBUG=True uv run python manage.py makemigrations --check --dry-run
uv run python manage.py test <app>
```

| Project | check | migrations | tests 3.14 | tests 3.13 |
|---|---|---|---|---|
| lab/Experiment-15-Django-ToDo | no issues | No changes detected | 14 OK | 14 OK |
| theory/Lecture 26_Django_Framework | no issues | No changes detected | 19 OK | 19 OK |

**Settings safety:**
* Debug off and no key → `ImproperlyConfigured: DJANGO_SECRET_KEY is not set…` (startup refused, as intended).
* `check --deploy` with a key and debug off: the `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` warnings are gone. With `DJANGO_HTTPS=True`, 3 items remain: `security.W005` (HSTS include subdomains) and `security.W021` (HSTS preload) are left off on purpose because they are hard to undo, and `mail.E001` because these lab projects use Django's console email backend.

**Python 3.12** (the new minimum) could not be tested: uv's managed Python 3.12 download failed on this machine ("Missing expected target directory"), and 3.12 is not installed. Django 6.1 officially supports 3.12.

## 5. FastAPI, Flask and SQL (Python virtualenv with each project's requirements)

| Command | Result |
|---|---|
| `pip install -r "theory/Lecture 5/requirements-dev.txt"` and Lecture 19's — base requirements now installed through `-r requirements.txt` | Installed |
| `pytest` in `theory/Lecture 5` | 6 passed |
| `pytest` in `theory/Lecture 19_RESTful_APIs` | 8 passed (the test database file it creates was removed) |
| `python crud_demo.py` (Lecture 15) | Exit 0; output identical to `crud-output.txt` apart from line endings |
| Flask test client (Lecture 3) | `/` 200, `/students` 200, `/students/1` 200, `/students/99` 404, `POST /students` 201 |
| FastAPI test client (Lecture 8) | `/` 200 (date/time page), `/gallery` 200, static SVG 200 |
| FastAPI test client (Lecture 37–39) | `/`, `/health`, `/students` all 200 |
| `library_schema.sql`, `normalized_orders.sql` on PostgreSQL 18 | 17 and 14 statements, no errors |
| `products_jsonb.sql` on PostgreSQL 18 (fresh schema) | 17 statements incl. GIN index and EXPLAIN ANALYZE, no errors |

## 6. Express / Node labs (outputs regenerated)

Each server was started, driven with curl, and stopped. The regenerated files are committed.

| Lab | Command / checks | Output file |
|---|---|---|
| 05 | `node script.js`, `script2.js`, `library.js` | `output.txt` |
| 07–08 | `node es6-features.js`, `node modules-demo.mjs`; to-do app adds a task in the browser | `output.txt` (unchanged content) |
| 12A | `/text`, `/html`, `/json`, `/calculate` ×2, `/students`, `/students/2`, `/students/99` (404), `POST /students/add`, `node script.js` | `test-output.txt` |
| 12B | Exercise 1: dashboard redirect, register, duplicate, wrong password, login, dashboard, logout. Exercise 2: two separate session lists, delete, theme cookie | `exercises-test-output.txt` |
| 13A (in-memory MongoDB) | signup 200, duplicate 409, missing field 400, `<script>` escaped, wrong password 401, unknown user 404, `username[$ne]` rejected 404, login 200, users list, stored password matches bcrypt format | `test-output.txt` |
| 13B (in-memory MongoDB) | 13-step API run: register, validation 400, wrong login 401, JWT login, no token 401, create, invalid enum 400, list, update, filter, delete, 404 after delete, `/me` hides the password | `test-output.txt` |
| Lecture 3 Express | `/`, `/students`, `/students/1`, `/students/99` (404), `/students/branch/CSE`, `/view/students` | — |
| Lecture 4 | `node fetch-students.js` against Lecture 3 → 2 CSE students | — |
| Lecture 8 Express SSR | `/` (302 → /students), `/about`, `/css/style.css` | — |
| Lecture 15 | `MONGO_URL=… node test-blog-models.js` → "All blog model tests passed (with database)" | — |
| Lecture 25, Express.js Task, Lecture 37–39 express-app | all documented routes 200 | — |

## 7. Documentation site

| Check | Before | After |
|---|---|---|
| Relative links in `docs/**/*.html` resolving inside `docs/` (custom checker; also checks case) | 85 broken of 249 | **0 broken of 299** |
| Raw `![](…)` Markdown left in report HTML | 44 | **0** |
| Relative links in all Markdown files | — | 0 broken (after the four new reports were added) |
| Links to GitHub generated by the build | — | The build stops if any target path is missing in the repository; all resolved |
| `python tools/build_docs.py --check` | — | "docs are up to date" |

**Homepage behaviour:**
* `file://` — opened directly in headless Edge: full page renders with styles and script, no fetch needed (`validation/screenshots/homepage-desktop-light.png`, `homepage-desktop-dark.png`).
* HTTP — served with `python -m http.server`, tested in the browser pane:
  * 375 × 812 mobile viewport: document width 375, no element overflows (`validation/screenshots/homepage-mobile-375.jpg`).
  * Search "postgres" → 3 of 27 (L13, Mid-Sem, II). Filter Django → 3 (L26, L29, 15); Django + SQLite → 1 (15); `aria-pressed` toggles; nonsense query → 0 with the empty-state message; "Clear filters" restores 27 and returns focus to the search box.
  * 0 broken images; 27 report links.
  * A generated report (Experiment 12A) renders its tables and 4 images as HTML, with working previous/next links.
* Browser pages in the coursework: Experiment 01 loads its 4 images from the new local SVGs; Experiment 07–08 to-do app adds a task; Assignment 1 loads; no console errors.

## 8. Not tested / remaining limitations

| Item | Reason |
|---|---|
| Docker image builds and `docker run` (Lecture 37–39, Docker Basic Commands, Express.js Task) | Docker Desktop engine was not running. The apps inside the images were tested directly |
| Python 3.12 | Not installed; uv's managed download failed here (see §4) |
| Screenshots in reports on GitHub Pages | Report images point at `raw.githubusercontent.com/YashKedia29/BackendDevelopment/main/…`. The GitHub repository is empty, so they load only after the repository is pushed |
| GitHub Pages deployment itself | Not possible before the push; site verified locally over HTTP and `file://` |
| Experiment 01 audio/video demo | Still streams from two external sites (soundhelix.com, w3schools.com); only the placeholder images were in scope |
| Lecture 3/4 DevTools and Postman screenshots | Interactive captures that were never made |
| Screenshot authenticity | 91 of 94 screenshots are copies from the reference repository (see SCREENSHOT_INVENTORY.md). They are flagged, not fixed |
| Coursework not in the repository | 32 inventory items (see REPOSITORY_COMPARISON.md §2) |
