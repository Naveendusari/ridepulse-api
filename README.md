# RidePulse API

A lightweight **FastAPI + SQLite** REST API built to track ride-hailing earnings, fuel costs, and net profit per ride (e.g., Rapido, Uber).

## Features
- **Automatic Database Setup:** Creates the `rides` table in SQLite (`ridepulse.db`) automatically on startup.
- **Full CRUD Operations:** Add, view, update, and delete rides with automatic `net_profit` calculation (`earnings - fuel_cost`).
- **Live Summary Analytics:** Aggregates total rides, total earnings, total fuel cost, and total net profit using SQL.
- **Interactive API Docs:** Built-in Swagger UI available at `/docs`.

## Tech Stack
- **Python 3**
- **FastAPI**
- **Uvicorn**
- **SQLite3**
- **Pydantic**

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check to confirm the API is live |
| `GET` | `/tables` | List tables in the SQLite database |
| `POST` | `/rides` | Add a new ride and calculate net profit |
| `GET` | `/rides` | Retrieve all saved rides |
| `PUT` | `/rides/{ride_id}` | Update a ride and recalculate net profit |
| `DELETE` | `/rides/{ride_id}` | Delete a ride by ID |
| `GET` | `/summary` | Get total rides, earnings, fuel cost, and net profit |

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Naveendusari/ridepulse-api.git
   cd ridepulse-api