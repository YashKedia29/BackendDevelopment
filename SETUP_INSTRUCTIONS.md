# Setup Instructions

How to install the tools, set up each project and run it on your own computer (Windows PowerShell commands; macOS/Linux equivalents in comments where they differ).

To publish the repository on GitHub, see [UPLOAD_INSTRUCTIONS.md](UPLOAD_INSTRUCTIONS.md).

---

## 1. Install the tools

| Tool | Version | Needed for | Download |
|---|---|---|---|
| Node.js (includes npm) | 18 or newer | All Express / JavaScript labs and lectures | <https://nodejs.org> |
| Python | 3.12 or newer | Django, FastAPI, Flask, SQLAlchemy | <https://www.python.org/downloads/> |
| uv | any recent | The two Django projects | `pip install uv` or <https://docs.astral.sh/uv/> |
| PostgreSQL | 14 or newer | My Notes, Lecture 14, Assignment II | <https://www.postgresql.org/download/> |
| MongoDB Community Server | 7 or newer | Experiments 13A, 13B; Lectures 13, 15 | <https://www.mongodb.com/try/download/community> |
| Docker Desktop | 24 or newer | Lecture 37–39, Docker tasks (optional) | <https://www.docker.com/products/docker-desktop/> |
| Git | any | Uploading to GitHub | <https://git-scm.com> |

Check the installs:

```powershell
node -v; npm -v; python --version; uv --version; psql --version; git --version
```

## 2. Get the code

Extract `Yash_Kedia_BackendDevelopment_Final.zip`. Every command below starts from the extracted `BackendDevelopment` folder.

## 3. Secrets and `.env` files

Passwords and secret keys are **never** stored in the code. Projects that need them have a `.env.example`; copy it to `.env` and fill in your own values:

```powershell
Copy-Item .env.example .env        # macOS/Linux: cp .env.example .env
```

| Folder | Variables |
|---|---|
| `lab/MyNotes` | `DATABASE_URL`, `PORT` |
| `lab/Experiment-13B-Mongo-Todo-JWT` | `MONGODB_URI`, `JWT_SECRET`, `PORT` |
| `lab/Experiment-15-Django-ToDo` | `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_HTTPS` |
| `theory/Lecture 26_Django_Framework` | same as above |

`.env` is listed in `.gitignore`, so it is never uploaded. Optional: `SESSION_SECRET` for Experiment 12B, `MONGO_URL` for Experiment 13A.

---

## 4. My Notes (Express + EJS + PostgreSQL) — `lab/MyNotes`

1. Create the database (in **psql** or **pgAdmin**):

   ```sql
   CREATE DATABASE mynotes;
   ```

2. Configure and run:

   ```powershell
   cd lab/MyNotes
   Copy-Item .env.example .env
   # edit .env:  DATABASE_URL=postgresql://postgres:<your password>@localhost:5432/mynotes
   npm install
   npm run db:init     # creates the notes table from schema.sql
   npm start           # open http://localhost:3000
   ```

3. Run the automated tests (no PostgreSQL needed — they use an in-memory emulator):

   ```powershell
   npm test            # 17 tests
   ```

**Common problems**

| Message | Fix |
|---|---|
| `DATABASE_URL is not set` | `.env` is missing or in the wrong folder — it must be inside `lab/MyNotes` |
| `password authentication failed` | Wrong user/password in `DATABASE_URL` |
| `relation "notes" does not exist` | Run `npm run db:init` |
| `EADDRINUSE :3000` | Another app uses port 3000 — set `PORT=3001` in `.env` |

---

## 5. Django projects

### Experiment 15 — Django To-Do

```powershell
cd lab/Experiment-15-Django-ToDo
Copy-Item .env.example .env          # sets DJANGO_DEBUG=True for local use
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver    # http://127.0.0.1:8000  (admin: /admin/)
uv run python manage.py test todo    # 14 tests
```

### Lectures 26–31 — Student Management System

```powershell
cd "theory/Lecture 26_Django_Framework"
Copy-Item .env.example .env
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
uv run python manage.py test students   # 19 tests
```

If you see `ImproperlyConfigured: DJANGO_SECRET_KEY is not set`, the `.env` file is missing — copy it from `.env.example`. For a public deployment set `DJANGO_DEBUG=False`, a real `DJANGO_SECRET_KEY`, your host names in `DJANGO_ALLOWED_HOSTS`, and `DJANGO_HTTPS=True` when served over HTTPS.

---

## 6. FastAPI and Flask lectures

Use a virtual environment per folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # macOS/Linux: source .venv/bin/activate
```

| Folder | Install | Run | Test |
|---|---|---|---|
| `theory/Lecture 5` | `pip install -r requirements-dev.txt` | `uvicorn main:app --reload` → <http://127.0.0.1:8000/docs> | `pytest` (6 tests) |
| `theory/Lecture 19_RESTful_APIs` | `pip install -r requirements-dev.txt` | `uvicorn main:app --reload` | `pytest` (8 tests) |
| `theory/Lecture 3/flask-demo` | `pip install -r requirements.txt` | `python app.py` → <http://localhost:5000> | — |
| `theory/Lecture 8/fastapi-jinja` | `pip install -r requirements.txt` | `uvicorn main:app --reload` | — |
| `theory/Lecture 15` | `pip install -r requirements.txt` | `python crud_demo.py` | — |

---

## 7. Express / JavaScript labs and lectures

In each folder: `npm install`, then the command shown.

| Folder | Run | Notes |
|---|---|---|
| `lab/Experiment-01-HTML5` | open `index.html` in a browser | no install needed |
| `lab/Experiment-05-JavaScript` | `node script.js`, `node script2.js`, `node library.js` | no install needed |
| `lab/Experiment-07-08-ES6-DOM` | `node es6-features.js`, `node modules-demo.mjs`; open `index.html` | no install needed |
| `lab/Experiment-12-Node-Express-EJS` | `npm start` (or `npm run dev` with nodemon) | port 3000 |
| `lab/Experiment-12B-Sessions-Cookies` | `npm start`, `npm run exercise1`, `npm run exercise2` | ports 3000 / 3001 / 3002 |
| `lab/Experiment-13A-Mongoose` | `node server.js` | MongoDB running on `localhost:27017` (or set `MONGO_URL`) |
| `lab/Experiment-13B-Mongo-Todo-JWT` | copy `.env.example` → `.env`, then `npm run dev` | needs MongoDB and a `JWT_SECRET` |
| `theory/Lecture 3/express-demo` | `node server.js` | port 3000 |
| `theory/Lecture 4` | `node fetch-students.js` | start the Lecture 3 server first |
| `theory/Lecture 8/express-ssr` | `node server.js` | port 3000 |
| `theory/Lecture 15` | `node test-blog-models.js` | add `MONGO_URL=...` to also test against MongoDB |
| `theory/Lecture 25_Express` | `npm start` | port 3000 |
| `theory/Express.js Task/express-project` | `node app.js` | port 3000 |
| `theory/Assignment/Assignment 1` | open `index.html` in a browser | notes saved in localStorage |

## 8. SQL scripts (PostgreSQL)

```powershell
psql -U postgres -d mynotes -f "theory/Lecture 14/library_schema.sql"
psql -U postgres -d mynotes -f "theory/Lecture 14/normalized_orders.sql"
psql -U postgres -c "CREATE DATABASE assignment2"
psql -U postgres -d assignment2 -f "theory/Assignment/Assignment 2/products_jsonb.sql"
```

Run Assignment II in its own database: Lecture 14 also creates a `products` table.

## 9. Docker (optional)

With Docker Desktop running:

```powershell
cd "theory/Lecture 37-39_Docker_Deployment/student-docker-api"
docker build -t student-api-fastapi:1.0 ./fastapi-app
docker build -t student-api-express:1.0 ./express-app
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

## 10. Coursework website (`docs/`)

Open `docs/index.html` directly in a browser, or serve it:

```powershell
python -m http.server 8000 --directory docs     # http://localhost:8000
```

The pages are generated from the READMEs. After editing a README or `tools/coursework.json`:

```powershell
pip install -r tools/requirements.txt
python tools/build_docs.py          # regenerate docs/
python tools/build_docs.py --check  # confirm docs/ is up to date
```
