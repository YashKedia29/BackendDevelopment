# Screenshot Inventory

Every screenshot in the repository, what it shows, and where it came from. Audited image-by-image on 2026-12-01.

**Read this before submitting.** 91 of the 94 coursework screenshots are byte-for-byte identical to the screenshots in the reference repository [UdayBansal0109/BackendDevelopment](https://github.com/UdayBansal0109/BackendDevelopment), compared file by file (identical file size and content). They were captured on another student's computer, and many show that student's name, SAP ID, Windows user folder, VS Code git blame, or an AI assistant panel. They are **not** evidence of work done by Yash Kedia and should be replaced with your own captures before they are used as coursework evidence. They have not been edited or relabelled.

The only screenshots created for this repository are the 3 in `lab/MyNotes/screenshot/` (Yash Kedia's own PostgreSQL Notes app, captured with headless Microsoft Edge during validation on 2026-12-01) and the homepage screenshots in `validation/screenshots/`.

## Legend

| Flag | Meaning |
|---|---|
| **Identity** | Shows another student's name, SAP ID (`590013278`), user folder (`C:\Users\uday bansal\…`), git blame author or login name |
| **AI panel** | An AI coding assistant's chat panel is visible next to the code ("Capturing …", "Recapture screenshots …") |
| **Reference copy** | Byte-identical to the reference repository |
| **Own capture** | Captured from this repository's code during validation |

## Laboratory

| Folder | Files | Shows | Flags |
|---|:-:|---|---|
| `lab/Experiment-01-HTML5/screenshot/` | 4 | `index.html` source in VS Code | Reference copy · Identity (git blame "Uday Bansal" in the status bar of 01 and 03) |
| `lab/Experiment-05-JavaScript/screenshot/` | 5 | `script.js`, `script2.js`, `library.js` and their Node output | Reference copy · Identity (output prints `name: 'Uday Bansal'`, user folder) · AI panel (01–03) |
| `lab/Experiment-07-08-ES6-DOM/screenshot/` | 5 | ES6 features, to-do app, modules code and output | Reference copy · Identity (`I am Uday, roll number 590013278`) · AI panel (01–05) |
| `lab/Experiment-12-Node-Express-EJS/screenshot/` | 4 | Node script, Express server, `/json`, `/user/:id` | Reference copy · Identity (`"name":"Uday Bansal","sapId":"590013278"`, user folder) |
| `lab/Experiment-12B-Sessions-Cookies/screenshot/` | 6 | Session login/logout, cookie set/get/delete | Reference copy · Identity in 01–03 (user folder, "Welcome back, Uday!"); 04–06 show only the browser |
| `lab/Experiment-13A-Mongoose/screenshot/` | 4 | Registration form, user registered, users list, login success | Reference copy · Identity (another student's email address, user folder); terminal shows an earlier stack trace |
| `lab/Experiment-13B-Mongo-Todo-JWT/screenshot/` | 4 | Server, model and middleware code; test output | Reference copy · Identity in 04 (username `uday` in the test output) |
| `lab/Experiment-15-Django-ToDo/screenshot/` | 4 | Home page, add task, Django admin, task operations | Reference copy · The logo shows as a broken image (the old `logo.png` was not a logo — fixed, see below) · 01 URL contains `?utm_source=chatgpt.com` · admin header shows another user name |
| `lab/MyNotes/screenshot/` | 3 | Notes list, add-note form, edit-note form | **Own capture** (PostgreSQL 18, headless Edge, 2026-12-01) |

## Theory

| Folder | Files | Shows | Flags |
|---|:-:|---|---|
| `theory/Lecture 3/screenshot/` | 4 | Express and Flask code, test output | Reference copy · Identity (git blame in 02) |
| `theory/Lecture 4/screenshot/` | 3 | `fetch-students.js`, curl output | Reference copy · Identity (git blame in 03) |
| `theory/Lecture 5/screenshot/` | 2 | Swagger UI, ReDoc | Reference copy · no identity visible |
| `theory/Lecture 8/screenshot/` | 4 | EJS students table, about page, FastAPI time and gallery pages | Reference copy · no identity visible |
| `theory/Lecture 14/screenshot/` | 4 | SQL scripts and their output | Reference copy · VS Code on the reference machine |
| `theory/Lecture 15/screenshot/` | 4 | SQLAlchemy models, CRUD demo, outputs | Reference copy · VS Code on the reference machine |
| `theory/Lecture 19_RESTful_APIs/screenshot/` | 1 | Swagger UI | Reference copy · no identity visible |
| `theory/Lecture 25_Express/screenshot/` | 2 | `app.js`, test output | Reference copy · VS Code on the reference machine |
| `theory/Lecture 26_Django_Framework/screenshot/` | 1 | API JSON in the browser | Reference copy · URL contains `?utm_source=chatgpt.com` |
| `theory/Lecture 29_Django_Testing_Debugging/screenshot/` | 2 | Failing and passing Django test runs | Reference copy · Identity (user folder in the terminal) |
| `theory/Lecture 37-39_Docker_Deployment/screenshot/` | 4 | FastAPI code, Dockerfiles, docker run output | Reference copy · VS Code on the reference machine |
| `theory/Docker Basic Commands/screenshot/` | 6 | nginx page, Dockerfile, custom image, export/restore | Reference copy · no identity visible |
| `theory/Express.js Task/screenshot/` | 8 | Express in Docker, files copied, image export | Reference copy · Identity in 04–06 (user folder) |
| `theory/Assignment/Assignment 1/screenshot/` | 5 | Notes app: light/dark mode, search, filter, completed note | Reference copy · no identity visible |
| `theory/Assignment/Assignment 2/screenshot/` | 5 | PostgreSQL/MongoDB outputs rendered as images, SQL file | Reference copy · no identity visible |

**Totals:** 94 coursework screenshots — 91 reference copies (about 60 with a visible identity or AI-panel issue), 3 own captures.

## Other images

| File | Notes |
|---|---|
| `lab/Experiment-15-Django-ToDo/todo/static/todo/images/logo.svg` | New SVG logo. The previous `logo.png` was a screenshot of a Django `TemplateDoesNotExist` error page (with another user's folder paths), so the header showed a broken image. |
| `lab/Experiment-01-HTML5/images/*.svg` | Local SVG illustrations replacing images that were loaded from `via.placeholder.com`. |
| `theory/Lecture 8/fastapi-jinja/static/images/campus.svg` | Static image served by the FastAPI gallery page. |
| `validation/screenshots/` | Homepage at desktop (light and dark) and 375 px mobile width, captured during validation. |

## File naming

All screenshot folders are named `screenshot/` and every file has a single `.png` extension. Fixed on 2026-12-01: the misspelled `sceernshot/` folders (Experiments 12A, 12B and 13A), 33 files ending in `.png.png`, the `Experiment-15-Screenshots/` file names containing an em dash, and the Experiment 13A names that did not match their content (`02-first login-success` showed a registration page).
