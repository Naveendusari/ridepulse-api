# RidePulse API

A lightweight **FastAPI + SQLite** REST API built to track ride-hailing earnings, fuel costs, and net profit per ride (e.g., Rapido, Uber, Swiggy), secured with **JWT authentication** and **bcrypt password hashing**.

## Features
- **JWT Authentication & Security:** Protects all ride and summary endpoints with Bearer tokens (`pyjwt`) and securely hashes passwords using `bcrypt` (`passlib`).
- **Automatic Database Setup:** Creates the `users` and `rides` tables in SQLite (`ridepulse.db`) automatically on startup.
- **Full CRUD Operations:** Add, view, update, and delete rides with automatic `net_profit` calculation (`earnings - fuel_cost`).
- **Optional Platform Filtering:** Filter rides by platform (case-insensitive) via query parameter (e.g., `/rides?platform=Rapido`).
- **Live Summary Analytics:** Aggregates total rides, total earnings, total fuel cost, and total net profit using SQL.
- **Interactive API Docs:** Built-in Swagger UI available at `/docs` with built-in **Authorize** lock support.

## Tech Stack
- **Python 3**
- **FastAPI**
- **Uvicorn**
- **SQLite3**
- **Pydantic**
- **PyJWT & Passlib (bcrypt)**

## API Endpoints

| Method | Endpoint | Auth Required | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | No | Health check to confirm the API is live |
| `GET` | `/tables` | No | List tables in the SQLite database |
| `POST` | `/register` | No | Register a new user account with a hashed password |
| `POST` | `/login` | No | Authenticate and receive a JWT access token |
| `POST` | `/rides` | Yes (Bearer) | Add a new ride and calculate net profit |
| `GET` | `/rides` | Yes (Bearer) | Retrieve all saved rides (supports `?platform=` filter) |
| `PUT` | `/rides/{ride_id}` | Yes (Bearer) | Update a ride and recalculate net profit |
| `DELETE` | `/rides/{ride_id}` | Yes (Bearer) | Delete a ride by ID |
| `GET` | `/summary` | Yes (Bearer) | Get total rides, earnings, fuel cost, and net profit |

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Naveendusari/ridepulse-api.git
   cd ridepulse-api