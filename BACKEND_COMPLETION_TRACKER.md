# Backend Development — Completion Tracker

Status of every coursework folder in this repository, with the verification that was actually run. IDs match [BACKEND_COURSEWORK_INVENTORY.md](BACKEND_COURSEWORK_INVENTORY.md); full commands and results are in [VALIDATION_REPORT.md](VALIDATION_REPORT.md).

_Last verified: 2026-12-01_

**Status values:** **Verified** — code runs and its checks pass · **Present** — files are in the repository, nothing executable to run · **Needs attention** — see the last column · **Not in repository** — required by the course, not committed.

> Screenshot evidence: 91 of the 94 screenshots are copies from another student's repository (see [SCREENSHOT_INVENTORY.md](SCREENSHOT_INVENTORY.md)). The status below is about the code, not the screenshots.

## Laboratory

| ID | Folder | Status | Verification (2026-12-01) |
|---|---|---|---|
| L-01 | `lab/Experiment-01-HTML5` | Verified | Loaded in a browser; the 4 images are now local SVGs; no console errors. Audio/video demos still load from external sites |
| L-05 | `lab/Experiment-05-JavaScript` | Verified | `node script.js`, `script2.js`, `library.js` → `output.txt` regenerated |
| L-07/08 | `lab/Experiment-07-08-ES6-DOM` | Verified | `node es6-features.js`, `node modules-demo.mjs` → `output.txt` regenerated; to-do app adds a task in the browser |
| L-12A | `lab/Experiment-12-Node-Express-EJS` | Verified | Server started, 9 routes requested with curl → `test-output.txt` regenerated |
| L-12B | `lab/Experiment-12B-Sessions-Cookies` | Verified | Exercises 1 and 2 driven with curl and cookie jars → `exercises-test-output.txt` regenerated |
| L-13A | `lab/Experiment-13A-Mongoose` | Verified | Against an in-memory MongoDB: signup, duplicate (409), missing field (400), XSS escaped, wrong password (401), unknown user (404), operator injection rejected, login, users list, bcrypt hash stored → `test-output.txt` |
| L-13B | `lab/Experiment-13B-Mongo-Todo-JWT` | Verified | Against an in-memory MongoDB: 13-step API run (register, validation, JWT login, protected CRUD, filters, 401/404) → `test-output.txt` |
| L-15 | `lab/Experiment-15-Django-ToDo` | Verified | `manage.py check`, `makemigrations --check`, 14 tests on Python 3.14 and 3.13 |
| MID-A | `lab/MyNotes` | Verified | 17 automated route tests (pg-mem); full create/read/update/delete and error cases over HTTP against a real PostgreSQL 18 server |

## Theory

| ID | Folder | Status | Verification (2026-12-01) |
|---|---|---|---|
| U1-L03 | `theory/Lecture 3` | Verified | Express routes (200/404, branch filter, EJS view) and Flask routes incl. `POST /students` (201) |
| U1-L04 | `theory/Lecture 4` | Verified | `node fetch-students.js` against the Lecture 3 server returns the CSE students |
| U1-L05 | `theory/Lecture 5` | Verified | `pytest` — 6 passed |
| U1-L06 | `theory/Lecture 6` | Present | Notes only; practical work is Experiment 12B |
| U1-L07 | `theory/Lecture 7` | Present | Notes; final task is Assignment I |
| U1-L08 | `theory/Lecture 8` | Verified | Express SSR (`/students` redirect, `/about`, stylesheet) and FastAPI + Jinja2 (`/`, `/gallery`, static SVG) |
| U2-L13 | `theory/Lecture 13` | Present | Notes |
| U2-L14 | `theory/Lecture 14` | Verified | `library_schema.sql` and `normalized_orders.sql` executed on PostgreSQL 18 without errors |
| U2-L15 | `theory/Lecture 15` | Verified | `python crud_demo.py` output matches `crud-output.txt`; `node test-blog-models.js` passes with a MongoDB |
| U2-L19 | `theory/Lecture 19_RESTful_APIs` | Verified | `pytest` — 8 passed |
| U3-L25 | `theory/Lecture 25_Express` | Verified | `GET /` → "API is running" |
| U3-L26–L31 | `theory/Lecture 26_Django_Framework` | Verified | `manage.py check`, `makemigrations --check`, 19 tests on Python 3.14 and 3.13 |
| U3-L29 | `theory/Lecture 29_Django_Testing_Debugging` | Present | Write-up; the tests it describes are the Lecture 26 suite (passing) |
| U4-D1..5 | `theory/Docker Basic Commands` | Present | Commands and screenshots only; Docker was not available for re-running |
| U4-Comb | `theory/Express.js Task` | Verified (app) | The Express app responds on `/` and `/api/students`; the Docker steps were not re-run |
| U4-L37 | `theory/Lecture 37-39_Docker_Deployment` | Verified (apps) | FastAPI and Express apps answer `/`, `/health`, `/students`; image builds not re-run (Docker engine not running) |
| A-1 | `theory/Assignment/Assignment 1` | Verified | Page loads, controls render, no console errors |
| A-2 | `theory/Assignment/Assignment 2` | Verified | `products_jsonb.sql` executed on PostgreSQL 18 (17 statements, GIN index, EXPLAIN) |

## Not in repository

32 inventory rows have no implementation committed — lab Experiment 00 (parts A and B), 02, 03, 04, 06, 09–11 and 14; Mid-Exam Sets B and C; Assignment 3; Lectures 16, 17, 18, 20, 22, 23, 24, 27, 28, 30, 31, 40–41, 42–43, 44–45, 46–47, 48, 49, 52, 55, 58 and 59. See the inventory for each item's requirements. Lectures 27–31 are partly covered inside the Lecture 26 Django project.

## Needs your action

| Item | Why |
|---|---|
| Replace the copied screenshots | They show another student's identity and machine; see [SCREENSHOT_INVENTORY.md](SCREENSHOT_INVENTORY.md) |
| Lecture 3/4 DevTools and Postman screenshots | Never captured |
| PBL repository | `YashKedia29/Backend-PBL` does not exist on GitHub; the README no longer links to it |
| Docker tasks | Re-run with Docker Desktop running if fresh evidence is needed |
