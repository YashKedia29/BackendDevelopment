// Creates the notes table from schema.sql using the DATABASE_URL in .env.
// Usage: npm run db:init
const fs = require("fs");
const path = require("path");
const db = require("./database");

const schema = fs.readFileSync(path.join(__dirname, "schema.sql"), "utf8");

db.query(schema)
    .then(() => console.log("notes table is ready"))
    .catch((error) => {
        console.error("Could not create the notes table:", error.message);
        process.exitCode = 1;
    })
    .finally(() => db.end());
