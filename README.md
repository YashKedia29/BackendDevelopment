<div align="center">

# Backend Development

### CSFS3008P | B.Tech CSE, Semester 5

**University of Petroleum and Energy Studies (UPES), Dehradun**

**Yash Kedia** | SAP ID: 590018490

</div>

---

## About This Repository

This repository holds coursework for the **Backend Development** course (CSFS3008P) at UPES: lecture exercises, laboratory experiments and assignments covering HTTP and REST APIs, relational and document databases, Express and Django, and Docker. The course has five units; the folders committed here cover Units 1–4 (see the [Coursework Inventory](BACKEND_COURSEWORK_INVENTORY.md) for items that are not in the repository).

**Coursework Website:** [YashKedia29.github.io/BackendDevelopment](https://YashKedia29.github.io/BackendDevelopment/)
| **Course Material:** [UPES SOCS Lectures](https://upessocs.github.io/#d=/Lectures/Backend%20Development/&f=list.txt)

---

## Table of Contents

- [Technologies Used](#technologies-used)
- [Repository Structure](#repository-structure)
- [Unit 1 — Introduction to Backend Development](#unit-1--introduction-to-backend-development)
- [Unit 2 — Databases and RESTful APIs](#unit-2--databases-and-restful-apis)
- [Unit 3 — Backend Frameworks](#unit-3--backend-frameworks)
- [Unit 4 — Deployment, CI/CD and Scaling](#unit-4--deployment-cicd-and-scaling)
- [Lab Experiments](#lab-experiments)
- [Assignments](#assignments)
- [PBL Assignment](#pbl-assignment)
- [Coursework Website](#coursework-website)
- [How to Run](#how-to-run)
- [Tracking Documents](#tracking-documents)

---

## Technologies Used

| Category | Technologies |
|---|---|
| **Languages** | JavaScript (ES6+), Python 3.12+, HTML5, CSS3, SQL |
| **Backend Frameworks** | Node.js, Express.js, FastAPI, Flask, Django |
| **Databases** | PostgreSQL (`pg`, JSONB), MongoDB (Mongoose), SQLite, SQLAlchemy |
| **Templating** | EJS, Jinja2 |
| **Authentication** | JWT (jsonwebtoken), bcryptjs, express-session, cookie-parser |
| **Containerization** | Docker, nginx |
| **Testing** | pytest, Django unittest, Node.js test runner with supertest and pg-mem |
| **API Documentation** | Swagger UI, ReDoc |
| **Tools** | curl, Postman, nodemon, uv |

---

## Repository Structure

```
backend/
├── lab/                              # Laboratory experiments
│   ├── Experiment-01-HTML5/          # HTML5 elements
│   ├── Experiment-05-JavaScript/     # JavaScript fundamentals
│   ├── Experiment-07-08-ES6-DOM/     # ES6, DOM and event handling
│   ├── Experiment-12-Node-Express-EJS/   # Express with EJS templates
│   ├── Experiment-12B-Sessions-Cookies/  # Sessions and cookies
│   ├── Experiment-13A-Mongoose/      # MongoDB with Mongoose
│   ├── Experiment-13B-Mongo-Todo-JWT/    # JWT authentication + todo API
│   ├── Experiment-15-Django-ToDo/    # Django to-do application
│   └── MyNotes/                      # Notes app (Express, EJS, PostgreSQL)
│
├── theory/                           # Lecture exercises and assignments
│   ├── Lecture 3/  ... Lecture 29/   # Individual lecture exercises
│   ├── Lecture 37-39_Docker_Deployment/  # Docker deployment
│   ├── Docker Basic Commands/        # Docker fundamentals
│   ├── Express.js Task/              # Express containerization
│   └── Assignment/                   # Graded assignments
│       ├── Assignment 1/             # Notes App (localStorage)
│       └── Assignment 2/             # PostgreSQL JSONB
│
├── docs/                             # GitHub Pages website (generated)
├── tools/                            # build_docs.py + coursework.json (website source)
├── validation/                       # homepage screenshots from validation
├── BACKEND_COURSEWORK_INVENTORY.md   # Course requirements and where each is implemented
└── BACKEND_COMPLETION_TRACKER.md     # Status and verification of each folder
```

---

## Unit 1 — Introduction to Backend Development

Covers server setup, HTTP fundamentals, REST API design, sessions, web storage and server-side rendering.

| Lecture | Topic | Stack | README | Report |
|:-:|---|---|:-:|:-:|
| 3 | Setting up the backend environment | Express, Flask | [View](theory/Lecture%203/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%203/Report.html) |
| 4 | HTTP requests, DevTools, curl, Postman, fetch | HTTP tools | [View](theory/Lecture%204/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%204/Report.html) |
| 5 | RESTful APIs with FastAPI | FastAPI, Swagger | [View](theory/Lecture%205/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%205/Report.html) |
| 6 | Sessions, cookies and state management | Theory | [View](theory/Lecture%206/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%206/Report.html) |
| 7 | localStorage, sessionStorage and JSON | JavaScript | [View](theory/Lecture%207/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%207/Report.html) |
| 8 | Server-side rendering and templating | EJS, Jinja2 | [View](theory/Lecture%208/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%208/Report.html) |

## Unit 2 — Databases and RESTful APIs

Covers relational and document databases, schema design, normalization and building RESTful APIs.

| Lecture | Topic | Stack | README | Report |
|:-:|---|---|:-:|:-:|
| 13 | Introduction to databases | PostgreSQL, MongoDB | [View](theory/Lecture%2013/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2013/Report.html) |
| 14 | Schema design and normalization (3NF) | PostgreSQL | [View](theory/Lecture%2014/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2014/Report.html) |
| 15 | Data modeling | SQLAlchemy, Mongoose | [View](theory/Lecture%2015/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2015/Report.html) |
| 19 | Implementing RESTful APIs | FastAPI, SQLAlchemy | [View](theory/Lecture%2019_RESTful_APIs/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2019_RESTful_APIs/Report.html) |

## Unit 3 — Backend Frameworks

Covers Express.js and Django in depth, including middleware, authentication, testing and debugging.

| Lecture | Topic | Stack | README | Report |
|:-:|---|---|:-:|:-:|
| 25 | Introduction to Express.js | Express | [View](theory/Lecture%2025_Express/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2025_Express/Report.html) |
| 26 | Django framework (includes L27-L31 features) | Django | [View](theory/Lecture%2026_Django_Framework/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2026_Django_Framework/Report.html) |
| 29 | Testing and debugging Django | Django, unittest | [View](theory/Lecture%2029_Django_Testing_Debugging/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2029_Django_Testing_Debugging/Report.html) |

## Unit 4 — Deployment, CI/CD and Scaling

Covers Docker fundamentals, containerization, deployment and CI/CD pipelines.

| Folder | Topic | Stack | README | Report |
|:-:|---|---|:-:|:-:|
| — | Docker basic commands | Docker, nginx | [View](theory/Docker%20Basic%20Commands/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Docker%20Basic%20Commands/Report.html) |
| — | Express.js containerized task | Express, Docker | [View](theory/Express.js%20Task/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Express.js%20Task/Report.html) |
| 37-39 | Deployment and containerization | Docker, FastAPI, Express | [View](theory/Lecture%2037-39_Docker_Deployment/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/theory/Lecture%2037-39_Docker_Deployment/Report.html) |

---

## Lab Experiments

Each experiment builds progressively from front-end basics to full-stack development with authentication and frameworks.

| # | Experiment | Technologies | README | Report |
|:-:|---|---|:-:|:-:|
| 01 | All elements of HTML5 | HTML5, CSS | [View](lab/Experiment-01-HTML5/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-01-HTML5/Report.html) |
| 05 | JavaScript arrays, objects and functions | JavaScript, Node.js | [View](lab/Experiment-05-JavaScript/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-05-JavaScript/Report.html) |
| 07-08 | ES6 features, DOM and event handling | ES6, DOM | [View](lab/Experiment-07-08-ES6-DOM/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-07-08-ES6-DOM/Report.html) |
| 12A | Node.js, Express and EJS templates | Express, EJS | [View](lab/Experiment-12-Node-Express-EJS/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-12-Node-Express-EJS/Report.html) |
| 12B | Sessions and cookies | Express, express-session | [View](lab/Experiment-12B-Sessions-Cookies/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-12B-Sessions-Cookies/Report.html) |
| 13A | MongoDB with Mongoose | Express, Mongoose | [View](lab/Experiment-13A-Mongoose/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-13A-Mongoose/Report.html) |
| 13B | JWT login and todo API | Express, MongoDB, JWT | [View](lab/Experiment-13B-Mongo-Todo-JWT/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-13B-Mongo-Todo-JWT/Report.html) |
| 15 | Django To-Do application | Django, SQLite | [View](lab/Experiment-15-Django-ToDo/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/Experiment-15-Django-ToDo/Report.html) |
| Mid-Sem | My Notes — create, view, edit, delete | Express, EJS, PostgreSQL | [View](lab/MyNotes/README.md) | [Report](https://YashKedia29.github.io/BackendDevelopment/lab/MyNotes/Report.html) |

> Full lab index with highlights: [lab/README.md](lab/README.md)

---

## Assignments

### Assignment I — Notes App with localStorage

A browser-based notes application built with HTML, CSS and vanilla JavaScript. Notes persist in `localStorage` and support CRUD operations, categories, search, filtering, import/export and dark mode.

| Feature | Status |
|---|:-:|
| Create, read, update, delete notes | Done |
| Persist across page refresh (localStorage) | Done |
| Search and category filter | Done |
| Import/export as JSON | Done |
| Dark mode with theme persistence | Done |
| Mark notes as complete/incomplete | Done |

**Screenshots:**

| Light Mode | Dark Mode |
|:-:|:-:|
| ![Notes in light mode](theory/Assignment/Assignment%201/screenshot/assignment-1-notes-light-mode.png) | ![Notes in dark mode](theory/Assignment/Assignment%201/screenshot/assignment-1-dark-mode.png) |

| Search | Category Filter | Completed Note |
|:-:|:-:|:-:|
| ![Search](theory/Assignment/Assignment%201/screenshot/assignment-1-search.png) | ![Filter](theory/Assignment/Assignment%201/screenshot/assignment-1-category-filter.png) | ![Complete](theory/Assignment/Assignment%201/screenshot/assignment-1-completed-note.png) |

> Full details: [Assignment 1 README](theory/Assignment/Assignment%201/README.md)

### Assignment II — PostgreSQL as SQL + NoSQL with JSONB

Demonstrates how PostgreSQL can serve as both a relational and document database using JSONB columns. Includes five conceptual questions (Part A) and seven hands-on tasks (Part B) with a MongoDB comparison.

| Task | Description |
|---|---|
| Part A | `json` vs `jsonb`, hybrid SQL+NoSQL tables, JSONB operators, GIN indexes, PostgreSQL vs MongoDB |
| Part B | Schema creation, 5 products in 3 categories, per-category queries, containment, `EXPLAIN ANALYZE` |

**Screenshots:**

| Products Table and Queries | EXPLAIN ANALYZE (Seq Scan vs Bitmap Index Scan) |
|:-:|:-:|
| ![PostgreSQL output](theory/Assignment/Assignment%202/screenshot/assignment-2-postgres-products.png) | ![EXPLAIN ANALYZE](theory/Assignment/Assignment%202/screenshot/assignment-2-postgres-explain.png) |

> Full details: [Assignment 2 README](theory/Assignment/Assignment%202/README.md)

---

## PBL Assignment

The Project-Based Learning assignment (a FastAPI Student Management API with Docker and a CI/CD pipeline) is **not part of this repository**. The previously linked repository `YashKedia29/Backend-PBL` does not exist on GitHub (checked 2026-12-01); add the link here once the PBL repository is published.

---

## How to Run

| Prerequisite | Version | Used by |
|---|---|---|
| Node.js and npm | 18+ | Labs 05, 07-08, 12A, 12B, 13A, 13B, MyNotes; Lectures 3, 4, 7, 8, 15, 25 |
| Python 3.12+ | with pip or [uv](https://docs.astral.sh/uv/) | Lab 15; Lectures 3 (Flask), 5, 8, 15, 19, 26, 29 |
| PostgreSQL | 14+ | MyNotes; Lecture 14 and Assignment II SQL scripts |
| MongoDB Community Server | 7+ | Labs 13A, 13B; Lectures 13, 15 |
| Docker Desktop | 24+ | Lecture 37-39, Docker tasks |

Full setup for every project: [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md). Each folder also has its own README with run commands and expected output.

Configuration that would otherwise be secret lives in environment variables, never in the code: copy the `.env.example` in `lab/MyNotes`, `lab/Experiment-13B-Mongo-Todo-JWT`, `lab/Experiment-15-Django-ToDo` and `theory/Lecture 26_Django_Framework` to `.env` and fill it in. `.env` files are ignored by Git.

Quick checks:

```bash
cd lab/MyNotes && npm install && npm test                                  # 17 route tests, no database server needed
cd lab/Experiment-15-Django-ToDo && uv run python manage.py test todo       # 14 tests
cd "theory/Lecture 26_Django_Framework" && uv run python manage.py test students   # 19 tests
cd "theory/Lecture 5" && pip install -r requirements-dev.txt && pytest      # 6 tests
cd "theory/Lecture 19_RESTful_APIs" && pip install -r requirements-dev.txt && pytest   # 8 tests
```

---

## Coursework Website

`docs/` is published with GitHub Pages. The pages are generated — edit the READMEs or `tools/coursework.json`, then rebuild:

```bash
pip install -r tools/requirements.txt
python tools/build_docs.py           # writes docs/index.html and every Report.html
python tools/build_docs.py --check   # exits 1 if docs/ is out of date
```

The homepage has the coursework list written directly into the HTML, so it works on GitHub Pages and when `docs/index.html` is opened straight from disk.

---

## Tracking Documents

- [Coursework Inventory](BACKEND_COURSEWORK_INVENTORY.md) — course requirements and where each one is implemented
- [Completion Tracker](BACKEND_COMPLETION_TRACKER.md) — status and verification of every folder
- [Screenshot Inventory](SCREENSHOT_INVENTORY.md) — every screenshot, what it shows and its provenance
- [Repository Comparison](REPOSITORY_COMPARISON.md) — this repository compared with the reference repository
- [Change Log](CHANGELOG_FINAL.md) and [Validation Report](VALIDATION_REPORT.md) — the latest round of fixes and how they were tested
- [What Changed for Yash Kedia](WHAT_CHANGED_FOR_YASH.md) — plain-language summary of the changes and next steps
- [Setup Instructions](SETUP_INSTRUCTIONS.md) — installing the tools and running every project
- [Upload Instructions](UPLOAD_INSTRUCTIONS.md) — pushing to GitHub and turning on GitHub Pages

---

<div align="center">

**Yash Kedia** | SAP ID: 590018490 | B.Tech CSE, Semester 5 | UPES, School of Computer Science

[Coursework Website](https://YashKedia29.github.io/BackendDevelopment/) | [Course Material](https://upessocs.github.io/#d=/Lectures/Backend%20Development/&f=list.txt)

</div>
