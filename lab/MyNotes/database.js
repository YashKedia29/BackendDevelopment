require("dotenv").config({ path: require("path").join(__dirname, ".env") });

const { Pool } = require("pg");

// The connection string comes from .env (see .env.example) - never hardcode it.
// If DATABASE_URL is not set, pg falls back to the standard PGHOST / PGUSER /
// PGPASSWORD / PGDATABASE / PGPORT environment variables.
if (!process.env.DATABASE_URL && !process.env.PGDATABASE) {
    console.warn(
        "DATABASE_URL is not set. Copy .env.example to .env and add your PostgreSQL connection string."
    );
}

const db = new Pool({
    connectionString: process.env.DATABASE_URL
});

module.exports = db;
