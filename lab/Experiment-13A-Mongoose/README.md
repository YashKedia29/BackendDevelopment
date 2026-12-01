# Experiment 13A — MongoDB + Mongoose User Registration and Login

**Course:** Backend Development (CSFS3008P) | **Lab**

---

## Objective

Build a user management system that stores users in MongoDB through a Mongoose schema and model, with registration, login and listing.

## Technologies

Node.js, Express.js, MongoDB, Mongoose

---

## Folder Structure

```
Experiment-13A-Mongoose/
├── server.js          # Express + Mongoose app
├── test-output.txt    # Test run
└── screenshot/        # Screenshots
```

## How to Run

```bash
npm install
node server.js                       # http://localhost:3000
# MongoDB Atlas instead of local:
MONGO_URL="mongodb+srv://..." node server.js
```

### Installing MongoDB (Windows)

1. Install **MongoDB Community Server** (MSI, Complete, Install as a Service) and **mongosh**.
2. Check: `Get-Service MongoDB` shows *Running*; `mongosh` connects to `127.0.0.1:27017`.
3. Useful commands: `show dbs`, `use userdb`, `db.users.find()`, `db.users.countDocuments()`.

---

## How It Works

| Step | Code |
|---|---|
| Connect | `mongoose.connect(DB_URL)` |
| Schema | `username` and `email` (required, unique), `password` (required, stores a bcrypt hash), `createdAt` (default `Date.now`) |
| Model | `mongoose.model('User', userSchema)` creates collection `users` |
| Register | `new User({...}).save()` — error code **11000** means duplicate username or email |
| Login | `User.findOne({ username })` + `bcrypt.compare()` |
| List | `User.find()` |

> **Security:** Passwords are hashed with bcrypt (`bcryptjs`) before they are saved, and every value shown in a page is HTML-escaped. Responses use status codes: 400 missing fields, 401 wrong password, 404 unknown user, 409 duplicate username or email.

## Test Results

```
=== Exp 13A test (MongoDB via Mongoose) ===
POST /signup yash -> [409] 
POST /signup duplicate -> already exists [409] 
POST /signup missing password -> are required [400] 
POST /signup <script> username -> [409] 
POST /login wrong pw -> Incorrect password [401] 
POST /login unknown -> User not found [404] 
POST /login operator injection -> User not found [404] 
POST /login ok -> Login successful! Welcome back, yash [200] 
GET /users -> Username:</strong> yash Username:</strong> &lt;script&gt;x&lt;/script&gt; 
Stored password is a bcrypt hash -> yes
```

Full output: [test-output.txt](test-output.txt)

## Screenshots

| Server Running | User Registered | Registered Users | Login Successful |
|:-:|:-:|:-:|:-:|
| ![](screenshot/01-server-running.png) | ![](screenshot/02-user-registered.png) | ![](screenshot/03-registered-users-list.png) | ![](screenshot/04-login-success.png) |

---

<div align="center">

[Lab Index](../README.md) | [Repository Home](../../README.md)

</div>
