// Route tests for My Notes.
// The real PostgreSQL pool in database.js is swapped for pg-mem (an in-memory
// PostgreSQL emulator) loaded with schema.sql, so no database server is needed.
// Run with: npm test
const { test, beforeEach } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const request = require("supertest");
const { newDb } = require("pg-mem");

const ROOT = path.join(__dirname, "..");
const schema = fs.readFileSync(path.join(ROOT, "schema.sql"), "utf8");

// Shared pool object whose query() is re-pointed at a fresh database per test
const pool = { query: (...args) => current.query(...args), end: async () => {} };
let current;

require.cache[require.resolve(path.join(ROOT, "database.js"))] = {
    id: "database", filename: "database", loaded: true, exports: pool
};
const app = require(path.join(ROOT, "main.js"));

beforeEach(() => {
    const mem = newDb();
    mem.public.none(schema);
    const { Pool } = mem.adapters.createPg();
    current = new Pool();
});

async function addNote(fields) {
    return request(app).post("/notes").type("form").send(fields);
}

async function allNotes() {
    return (await current.query("SELECT * FROM notes ORDER BY id")).rows;
}

test("GET / shows the empty state", async () => {
    const res = await request(app).get("/");
    assert.equal(res.status, 200);
    assert.match(res.text, /No notes yet/);
    assert.match(res.text, /0 notes/);
});

test("static stylesheet is served", async () => {
    const res = await request(app).get("/style.css");
    assert.equal(res.status, 200);
    assert.match(res.headers["content-type"], /text\/css/);
});

test("GET /notes/new renders the form", async () => {
    const res = await request(app).get("/notes/new");
    assert.equal(res.status, 200);
    assert.match(res.text, /Add a Note/);
    assert.match(res.text, /action="\/notes"/);
});

test("create: valid note is saved and redirects home", async () => {
    const res = await addNote({ title: "  Exam  ", content: "Revise EJS", category: "Study" });
    assert.equal(res.status, 302);
    assert.equal(res.headers.location, "/");
    const rows = await allNotes();
    assert.equal(rows.length, 1);
    assert.equal(rows[0].title, "Exam");
    assert.equal(rows[0].category, "Study");
});

test("create: empty category defaults to General", async () => {
    await addNote({ title: "T", content: "C", category: "" });
    assert.equal((await allNotes())[0].category, "General");
});

test("read: saved notes appear on the home page", async () => {
    await addNote({ title: "First", content: "Hello <b>world</b>", category: "Work" });
    const res = await request(app).get("/");
    assert.equal(res.status, 200);
    assert.match(res.text, /First/);
    assert.match(res.text, /1 notes/);
    // EJS escapes user content
    assert.match(res.text, /Hello &lt;b&gt;world&lt;\/b&gt;/);
});

test("create: missing title or content returns 400 without crashing", async () => {
    for (const body of [{}, { content: "x" }, { title: "x" }, { title: "   ", content: "   " }]) {
        const res = await addNote(body);
        assert.equal(res.status, 400, JSON.stringify(body));
        assert.match(res.text, /Title and content are required/);
    }
    assert.equal((await allNotes()).length, 0);
});

test("create: missing category does not crash (regression for .trim() on undefined)", async () => {
    const res = await addNote({ title: "No category", content: "body" });
    assert.equal(res.status, 302);
    assert.equal((await allNotes())[0].category, "General");
});

test("create: array-valued fields are rejected with 400", async () => {
    const res = await request(app).post("/notes").type("form").send("title=a&title=b&content=c");
    assert.equal(res.status, 400);
});

test("create: over-long title and category return 400", async () => {
    let res = await addNote({ title: "x".repeat(151), content: "c" });
    assert.equal(res.status, 400);
    res = await addNote({ title: "t", content: "c", category: "y".repeat(51) });
    assert.equal(res.status, 400);
    assert.equal((await allNotes()).length, 0);
});

test("edit: form loads with the saved values", async () => {
    await addNote({ title: "Old", content: "Old body", category: "Study" });
    const { id } = (await allNotes())[0];
    const res = await request(app).get(`/notes/${id}/edit`);
    assert.equal(res.status, 200);
    assert.match(res.text, /value="Old"/);
    assert.match(res.text, new RegExp(`action="/notes/${id}/edit"`));
});

test("update: valid change is saved", async () => {
    await addNote({ title: "Old", content: "Old body", category: "Study" });
    const { id } = (await allNotes())[0];
    const res = await request(app).post(`/notes/${id}/edit`).type("form")
        .send({ title: "New", content: "New body", category: "" });
    assert.equal(res.status, 302);
    const row = (await allNotes())[0];
    assert.equal(row.title, "New");
    assert.equal(row.content, "New body");
    assert.equal(row.category, "General");
});

test("update: invalid input returns 400 and keeps the note", async () => {
    await addNote({ title: "Keep", content: "Keep body" });
    const { id } = (await allNotes())[0];
    const res = await request(app).post(`/notes/${id}/edit`).type("form").send({ title: "" });
    assert.equal(res.status, 400);
    assert.match(res.text, /Title and content are required/);
    assert.equal((await allNotes())[0].title, "Keep");
});

test("delete: note is removed", async () => {
    await addNote({ title: "Bye", content: "x" });
    const { id } = (await allNotes())[0];
    const res = await request(app).post(`/notes/${id}/delete`);
    assert.equal(res.status, 302);
    assert.equal((await allNotes()).length, 0);
});

test("unknown or malformed ids return 404", async () => {
    for (const id of ["999", "abc", "0", "1.5", "99999999999"]) {
        assert.equal((await request(app).get(`/notes/${id}/edit`)).status, 404, `edit ${id}`);
        assert.equal((await request(app).post(`/notes/${id}/delete`)).status, 404, `delete ${id}`);
        const upd = await request(app).post(`/notes/${id}/edit`).type("form").send({ title: "a", content: "b" });
        assert.equal(upd.status, 404, `update ${id}`);
    }
});

test("database failure returns 500 instead of crashing", async () => {
    current = { query: async () => { throw new Error("connection refused"); } };
    const original = console.log;
    console.log = () => {};
    try {
        assert.equal((await request(app).get("/")).status, 500);
        assert.equal((await addNote({ title: "a", content: "b" })).status, 500);
    } finally {
        console.log = original;
    }
});

test("unknown routes return 404", async () => {
    assert.equal((await request(app).get("/nope")).status, 404);
});
