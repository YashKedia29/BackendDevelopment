const express = require("express");
const path = require("path");
const db = require("./database");

const app = express();

app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));

app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "public")));

// Limits match the columns in schema.sql
const TITLE_MAX = 150;
const CATEGORY_MAX = 50;

// Form values can be missing, or arrays (e.g. title[]=a&title[]=b),
// so only accept strings and trim them safely.
function clean(value) {
    return typeof value === "string" ? value.trim() : "";
}

function readNote(body) {
    return {
        title: clean(body && body.title),
        content: clean(body && body.content),
        category: clean(body && body.category)
    };
}

function validate(note) {
    if (!note.title || !note.content) {
        return "Title and content are required.";
    }
    if (note.title.length > TITLE_MAX) {
        return `Title must be ${TITLE_MAX} characters or fewer.`;
    }
    if (note.category.length > CATEGORY_MAX) {
        return `Category must be ${CATEGORY_MAX} characters or fewer.`;
    }
    return null;
}

// Note ids are SERIAL integers; anything else cannot exist
function isValidId(id) {
    return /^[1-9][0-9]{0,9}$/.test(id) && Number(id) <= 2147483647;
}

app.get("/", async (req, res) => {
    try {
        const result = await db.query(
            "SELECT * FROM notes ORDER BY created_at DESC"
        );

        res.render("index",
        {
            notes: result.rows,
            error: null
        });
    }
    catch (error)
    {
        console.log(error);
        res.status(500).render("index",
        {
            notes: [],
            error: "Database error"
        });
    }
});

app.get("/notes/new", (req, res) => {
    res.render("new",
    {
        error: null,
        note:
        {
            title: "",
            content: "",
            category: ""
        }
    });
});

app.post("/notes", async (req, res) => {
    const note = readNote(req.body);
    const error = validate(note);

    if (error)
        {
        return res.status(400).render("new",
        {
            error,
            note
        });
    }

    try {
        await db.query(
            "INSERT INTO notes (title, content, category) VALUES ($1, $2, $3)",
            [note.title, note.content, note.category || "General"]
        );

        res.redirect("/");
    }
    catch (error)
    {
        console.log(error);
        res.status(500).send("Could not save note.");
    }
});

app.get("/notes/:id/edit", async (req, res) => {
    if (!isValidId(req.params.id)) {
        return res.status(404).send("Note not found.");
    }

    try {
        const result = await db.query(
            "SELECT * FROM notes WHERE id = $1",
            [req.params.id]
        );

        if (result.rows.length == 0) {
            return res.status(404).send("Note not found.");
        }

        res.render("edit",
        {
            error: null,
            note: result.rows[0]
        });

    }
    catch (error)
    {
        console.log(error);
        res.status(500).send("Could not load note.");
    }
});

app.post("/notes/:id/edit", async (req, res) => {
    if (!isValidId(req.params.id)) {
        return res.status(404).send("Note not found.");
    }

    const note = readNote(req.body);
    const error = validate(note);

    if (error)
        {
        return res.status(400).render("edit",
        {
            error,
            note: {
                id: req.params.id,
                ...note
            }
        });
    }

    try {
        const result = await db.query(
            "UPDATE notes SET title = $1, content = $2, category = $3 WHERE id = $4",
            [note.title, note.content, note.category || "General", req.params.id]
        );

        if (result.rowCount === 0) {
            return res.status(404).send("Note not found.");
        }

        res.redirect("/");

    } catch (error) {
        console.log(error);
        res.status(500).send("Could not update note.");
    }
});

app.post("/notes/:id/delete", async (req, res) => {
    if (!isValidId(req.params.id)) {
        return res.status(404).send("Note not found.");
    }

    try {
        const result = await db.query(
            "DELETE FROM notes WHERE id = $1",
            [req.params.id]
        );

        if (result.rowCount === 0) {
            return res.status(404).send("Note not found.");
        }

        res.redirect("/");

    } catch (error) {
        console.log(error);
        res.status(500).send("Could not delete note.");
    }
});

// Anything else
app.use((req, res) => {
    res.status(404).send("Page not found.");
});

// Start the server only when run directly (node main.js),
// so the tests can import the app without opening a port.
if (require.main === module) {
    const PORT = Number(process.env.PORT) || 3000;

    app.listen(PORT, () => {
        console.log(`Server running at http://localhost:${PORT}`);
    });
}

module.exports = app;
