# My Notes — PostgreSQL Notes Application

**Course:** Backend Development (CSFS3008P) | **Student:** Yash Kedia (590018490)

---

## Objective

A notes application where a user can create, view, edit and delete notes. Notes are stored in PostgreSQL and the pages are rendered on the server with EJS.

## Technologies

Node.js, Express.js, EJS, PostgreSQL (`pg` driver), dotenv

---

## Folder Structure

```
MyNotes/
├── main.js            # Express app and all routes
├── database.js        # PostgreSQL connection pool (reads DATABASE_URL from .env)
├── schema.sql         # notes table
├── init-db.js         # creates the table from schema.sql (npm run db:init)
├── views/
│   ├── index.ejs      # all notes
│   ├── new.ejs        # add-note form
│   └── edit.ejs       # edit-note form
├── public/style.css   # styles
├── test/notes.test.js # automated route tests (no database server needed)
├── screenshot/ 
├── .env.example       # template for your local .env (never commit .env)
└── package.json
```

## How to Run

1. Install [PostgreSQL](https://www.postgresql.org/download/) and create a database:

   ```bash
   createdb mynotes          # or in psql: CREATE DATABASE mynotes;
   ```

2. Configure the connection:

   ```bash
   cp .env.example .env      # Windows PowerShell: Copy-Item .env.example .env
   # then edit DATABASE_URL in .env with your own user and password
   ```

3. Install, create the table and start:

   ```bash
   npm install
   npm run db:init           # runs schema.sql (or: psql -d mynotes -f schema.sql)
   npm start                 # http://localhost:3000 (PORT in .env)
   ```

4. Run the tests:

   ```bash
   npm test
   ```

   The tests replace the real database with [pg-mem](https://github.com/oguimbal/pg-mem), an in-memory PostgreSQL emulator loaded with `schema.sql`, so they run without a PostgreSQL server.

---

## Database Schema

```sql
CREATE TABLE IF NOT EXISTS notes (
    id SERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(50) NOT NULL DEFAULT 'General',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

## Routes

| Method | Route | Purpose | Responses |
|:-:|---|---|---|
| `GET` | `/` | List all notes, newest first | 200, 500 if the database is unavailable |
| `GET` | `/notes/new` | Add-note form | 200 |
| `POST` | `/notes` | Validate and insert a note | 302 → `/`, 400 if invalid |
| `GET` | `/notes/:id/edit` | Edit form with the saved values | 200, 404 if the note does not exist |
| `POST` | `/notes/:id/edit` | Validate and update a note | 302 → `/`, 400 if invalid, 404 if missing |
| `POST` | `/notes/:id/delete` | Delete a note | 302 → `/`, 404 if missing |

## Validation

- Title and content are required; surrounding spaces are trimmed, so a title of only spaces is rejected.
- Title is limited to 150 characters and category to 50 (the column sizes in `schema.sql`).
- An empty category is saved as `General`.
- Missing or non-text form fields never crash the server — the form is shown again with an error and HTTP 400.
- Ids that are not positive integers return 404 without querying the database.
- All queries use parameters (`$1`, `$2`, …), and EJS escapes note content when it is displayed.

## Screenshots

| All Notes | Add Note | Edit Note |
|:-:|:-:|:-:|
| ![All notes](screenshot/01-notes-list.png) | ![Add note form](screenshot/02-add-note-form.png) | ![Edit note form](screenshot/03-edit-note-form.png) |

---

<div align="center">

[Lab Index](../README.md) | [Repository Home](../../README.md)

</div>
