# Change Log — 2026-12-01

All changes made to the repository as received (`BackendDevelopment-main`). The received state was committed locally as a baseline first, so every change below can be reviewed with `git diff`. Totals (`git status -M` against the baseline): **33 files added, 13 deleted, 77 modified, 43 renamed**. Test evidence is in [VALIDATION_REPORT.md](VALIDATION_REPORT.md); the comparison with the reference repository is in [REPOSITORY_COMPARISON.md](REPOSITORY_COMPARISON.md).

---

## 1. My Notes application (`lab/MyNotes`)

The folder contained the reference repository's MongoDB notes app, not the student's own app. It was replaced with the app from `My-Notes.zip` (`My-Notes-Final/My-Notes-Postgres-Simple`).

**Preserved from the original app:** all routes (`/`, `/notes/new`, `POST /notes`, `/notes/:id/edit`, `POST /notes/:id/edit`, `POST /notes/:id/delete`), the three EJS pages, `style.css` (unchanged), the error messages, the `General` default category, `schema.sql` and the `pg` connection pool.

**Changes:**

| File | Change |
|---|---|
| `main.js` | Safe validation helper (no `.trim()` on undefined or array values); title ≤ 150 and category ≤ 50 characters (the column sizes); HTTP 400 on invalid input (form re-shown with the error), 404 for missing or non-numeric ids, 404 when an update/delete matches no row, 500 on database errors; port from `PORT`; 404 page; `module.exports = app` so tests can import it; views and static files served from `views/` and `public/` |
| `database.js` | Loads `.env` from the app folder; clear warning when `DATABASE_URL` is missing; no credentials in code |
| `views/*.ejs` | Moved into `views/`; added `lang`, charset and viewport meta tags to `index.ejs` and `new.ejs` (`edit.ejs` already had them). Layout unchanged |
| `public/style.css` | The original stylesheet, moved into `public/` |
| `init-db.js` (new) | `npm run db:init` creates the table from `schema.sql` |
| `test/notes.test.js` (new) | 17 tests with the Node.js test runner, supertest and pg-mem (in-memory PostgreSQL), including a regression test for missing `category`/`title` |
| `package.json` | Name, description, author **Yash Kedia**, `start` / `db:init` / `test` scripts, Node ≥ 18, dev dependencies `pg-mem` and `supertest` |
| `.env.example`, `.gitignore` (new) | Placeholder connection string; `.env` and `node_modules/` ignored. The real `.env` from the ZIP (which contains a database password) was **not** copied |
| `README.md` | Rewritten for the PostgreSQL app: setup, schema, routes with status codes, validation rules, tests |
| `screenshot/` | 4 screenshots of the MongoDB app removed; 3 new screenshots of this app (list, add, edit) captured during validation |
| Removed | `server.js` (MongoDB app) |

## 2. The 11 listed defects

| # | Defect | Verified? | Fix |
|:-:|---|---|---|
| 1 | Broken links in `docs/**/Report.html` | Yes — **85** broken relative links, plus 44 Markdown images left as raw `![](…)` text inside tables | New generator `tools/build_docs.py` rebuilds every report from its README and rewrites links: other READMEs → the matching Report.html, images → raw.githubusercontent.com, other files → github.com blob/tree. URL-encoded, case-checked; the build fails on any link to a missing file. **0** broken after |
| 2 | `docs/index.html` depends on `fetch()`; generic design | Yes — `fetch("data/coursework.json")` | New static homepage generated at build time (no runtime fetch); new design (see §4) |
| 3 | Django security settings | Yes, both projects | `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` from environment / `.env`; debug off by default; startup fails without a key unless debug or tests; optional `DJANGO_HTTPS=True` hardening; `.env.example` added; READMEs updated |
| 4 | Python version mismatch | Yes — `>=3.14` vs "3.12+" | Django 6.1 supports 3.12+, so `requires-python = ">=3.12"`; removed `.python-version` pins (3.14); `uv.lock` regenerated with `uv lock`; descriptions filled in. No CI configuration exists in the repository |
| 5 | Notes crash on missing `category`/`title` | Yes in the old MongoDB app (`title.trim()` on undefined). The student's own app did not call `.trim()` but accepted whitespace-only input and returned 200 for errors | Validation helper and 400 responses (§1); regression tests |
| 6 | `via.placeholder.com` images in Experiment 01 | Yes — 4 references | 4 local SVGs in `lab/Experiment-01-HTML5/images/`, explicit sizes, better alt text |
| 7 | Plaintext password in `users.json` | Yes; unused (README said "no longer used") | File deleted, README tree updated. Also: Experiment 13A stored new passwords in plain text — now hashed with bcrypt (§3) |
| 8 | Naming clutter | Yes — 14 files in `sceernshot/` (3 folders), 33 `.png.png` files, 4 Experiment 15 names with an em dash | 42 screenshots renamed (the 4 `.png.png` files of the old MongoDB Notes app were deleted instead); every screenshot folder is now `screenshot/`; misleading 13A names fixed (`02-first login-success` showed a registration page); all README/report references updated |
| 9 | Empty `author` fields | Yes — 10 `package.json` files | `lab/MyNotes/package.json` set to **Yash Kedia**. The other 9 belong to projects that are identical to the reference repository and were deliberately left unchanged — see REPOSITORY_COMPARISON.md §4 |
| 10 | `requirements-dev.txt` omits base requirements | Yes — Lectures 5 and 19 | Both start with `-r requirements.txt`; installing them was verified by running pytest |
| 11 | Session-style tracking notes | Yes | `GITHUB_SYNC_INVENTORY.md` deleted (push log with stale commit hashes); `BACKEND_COMPLETION_TRACKER.md` rewritten with verified status only; "you moved…" / Recycle Bin notes removed from the inventory, "Removed (Recycle Bin)" → "Not in repository"; `SCREENSHOT_INVENTORY.md` rewritten from an image-by-image audit |

## 3. Other issues found and fixed

| Area | Issue | Fix |
|---|---|---|
| Experiment 15 | `static/todo/images/logo.png` was a screenshot of a Django error page, not a logo (broken image in the header) | Replaced with `logo.svg`; template, test and README updated |
| Experiment 13A | Plaintext passwords; user input echoed into HTML without escaping (XSS); `username[$ne]=` query-operator injection possible; every response 200 | bcrypt hashing (`bcryptjs`), `escapeHtml()` on all output, `String()` on query input, status codes 400/401/404/409/500; README updated |
| Experiment 12B | Session secrets hardcoded (`'mysecretkey'`, fallback strings) | `SESSION_SECRET` from environment, random key otherwise; README note |
| Dependencies | Known vulnerabilities (body-parser, qs, mongoose) in 12A, 12B, 13A | `npm audit fix` (non-breaking); all 11 Node projects now report 0 vulnerabilities |
| Lecture 37–39 | Express Docker app had no lockfile | `package-lock.json` generated |
| Recorded outputs | Several outputs had the name edited by hand | Experiments 05, 07–08, 12A, 12B, 13A and 13B outputs regenerated by running the code |
| README | Linked a PBL repository that does not exist; claimed CI/CD, Docker Compose and "complete coursework" | PBL section states the repository is not published; claims corrected; PostgreSQL prerequisite, `.env` guidance, quick test commands and website build instructions added |
| Footer links | `lab/README.md`, `theory/README.md`, Lecture 37–39 README linked the missing PBL repository | Links removed |

## 4. Homepage and documentation site

* **Generated, not hand-edited:** `python tools/build_docs.py` writes `docs/index.html` and all 27 reports from `tools/coursework.json` and the READMEs; `--check` reports stale output.
* **Works offline:** the coursework list is in the HTML; the only script (`assets/js/site.js`) adds search and filters, and the page is complete without it. Verified from `file://` and over HTTP.
* **Design:** warm paper background, near-black ink, a single oxblood accent; serif headings with system fonts only (no web-font downloads); a syllabus-style index (monospace codes, title, description, technology tags, source link) grouped by unit; an identity strip with name, SAP ID, faculty and contents; automatic dark mode; print styles. No gradients, glass effects, animations or invented statistics — the only numbers are real folder counts.
* **Explorer:** text search (press `/` to focus, `Esc` clears) and technology filter buttons with `aria-pressed`, a live result count, and an empty state with "Clear filters".
* **Accessibility:** semantic landmarks, skip link, visible focus outlines, keyboard-operable controls, `prefers-reduced-motion` respected.
* **Reports:** breadcrumb, code, title, description, tags, source link, rendered README (tables and images now render), previous/next within the section.
* Removed: `docs/assets/css/style.css`, `report.css`, `docs/assets/js/app.js`, `docs/data/coursework.json` (moved to `tools/coursework.json`). Added: `docs/assets/css/site.css`, `docs/assets/js/site.js`, `docs/assets/img/favicon.svg`.

## 5. Added, deleted and renamed files

**Added (33):** `CHANGELOG_FINAL.md`, `VALIDATION_REPORT.md`, `REPOSITORY_COMPARISON.md`, `UPLOAD_INSTRUCTIONS.md`, `SETUP_INSTRUCTIONS.md`, `WHAT_CHANGED_FOR_YASH.md` · `tools/build_docs.py`, `tools/requirements.txt` · `docs/assets/css/site.css`, `docs/assets/js/site.js`, `docs/assets/img/favicon.svg` · `lab/Experiment-01-HTML5/images/` (4 SVGs) · `lab/Experiment-15-Django-ToDo/.env.example`, `todo/static/todo/images/logo.svg` · `theory/Lecture 26_Django_Framework/.env.example` · `lab/MyNotes/`: `.env.example`, `.gitignore`, `database.js`, `init-db.js`, `main.js`, `schema.sql`, `views/edit.ejs`, `test/notes.test.js`, 3 screenshots · `theory/Lecture 37-39_Docker_Deployment/student-docker-api/express-app/package-lock.json` · `validation/screenshots/` (3 images).

**Deleted (13):** `GITHUB_SYNC_INVENTORY.md` · `docs/assets/css/style.css`, `docs/assets/css/report.css`, `docs/assets/js/app.js` · `lab/Experiment-13A-Mongoose/users.json` · `lab/Experiment-15-Django-ToDo/.python-version`, `todo/static/todo/images/logo.png` · `theory/Lecture 26_Django_Framework/.python-version` · `lab/MyNotes/server.js` and the 4 MongoDB-app screenshots.

**Renamed (43):** 42 screenshots (38 for the `screenshot/` folder name and single `.png` extension, 4 Experiment 15 files given ASCII names) and `docs/data/coursework.json` → `tools/coursework.json`. Full list: `git diff --name-status -M` against the baseline commit.

**Modified (77):** all 27 Report.html files and `docs/index.html` (regenerated); 16 READMEs; Django `settings.py`, `pyproject.toml`, `uv.lock` (×2), Experiment 15 `header.html` and `tests.py`; Experiment 01 `index.html`; Experiment 12B `server.js`, `exercise1-login.js`, `exercise2-todo.js`; Experiment 13A `server.js`, `package.json`; `package-lock.json` files (audit fixes in 12A, 12B, 13A; My Notes regenerated); 5 recorded output files (07–08 was regenerated with identical content); Lecture 5/19 `requirements-dev.txt`; `.gitignore`; the tracking documents.
