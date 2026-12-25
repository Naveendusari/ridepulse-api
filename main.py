from fastapi import FastAPI
import sqlite3   #Built-in python tool to talk to SQlite db

app = FastAPI()

@app.get("/")
def home():
    return{"welcome to ridepulse":"welcome naveen"}

@app.get("/tables")  # Creates a GET URL endpoint at /tables
def get_tables():
    conn = sqlite3.connect("ridepulse.db")  # Open a connection to ridepulse.db
    cursor = conn.cursor()  # Create a "pen/worker" to run SQL commands
    
    # Ask SQLite for the names of all tables inside this database
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    
    # Grab the first item (the table name) from each result row into a list
    tables = [row[0] for row in cursor.fetchall()]
    
    conn.close()  # Always close the database connection when done
    return {"tables": tables}  # Send the list back as JSON

def init_db():
    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    cursor = conn.cursor()  # Create cursor to run SQL commands

    # Create a 'rides' table if it doesn't already exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rides (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Auto-generated unique ID
            platform TEXT NOT NULL,                -- e.g., 'Rapido' or 'Uber'
            earnings REAL NOT NULL,                -- Amount earned
            fuel_cost REAL NOT NULL,               -- Fuel spent
            net_profit REAL NOT NULL               -- No comma after the last column
        )
    """)

    conn.commit()  # Save the changes to the database
    conn.close()   # Close the database connection

init_db()  # Run this function once when the server starts

from pydantic import BaseModel  # Tool to define the shape of incoming JSON data

# Define what information a user must send when adding a ride
class RideInput(BaseModel):
    platform: str     # e.g., "Rapido" or "Uber"
    earnings: float   # Amount earned from the ride
    fuel_cost: float  # Fuel spent on the ride

@app.post("/rides")  # Creates a POST endpoint at /rides to save new data
def add_ride(ride: RideInput):
    # Calculate net profit automatically
    net_profit = ride.earnings - ride.fuel_cost

    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    cursor = conn.cursor()                  # Create cursor to run SQL

    # Insert the new ride into the 'rides' table safely using '?' placeholders
    cursor.execute("""
        INSERT INTO rides (platform, earnings, fuel_cost, net_profit)
        VALUES (?, ?, ?, ?)
    """, (ride.platform, ride.earnings, ride.fuel_cost, net_profit))

    conn.commit()  # Save the new row permanently
    new_id = cursor.lastrowid  # Grab the auto-generated ID of this ride
    conn.close()   # Close the database connection

    # Send back a confirmation with the saved ride details
    return {
        "id": new_id,
        "platform": ride.platform,
        "earnings": ride.earnings,
        "fuel_cost": ride.fuel_cost,
        "net_profit": net_profit
    }

from typing import Optional  # Lets a query parameter be optional

@app.get("/rides")  # Works for both /rides AND /rides?platform=Rapido
def get_rides(platform: Optional[str] = None):
    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    conn.row_factory = sqlite3.Row          # Lets us access columns by name
    cursor = conn.cursor()                  # Create cursor to run SQL

    if platform:
        # If the user passed a platform, filter rows matching it (case-insensitive)
        cursor.execute(
            "SELECT * FROM rides WHERE LOWER(platform) = LOWER(?)",
            (platform,)
        )
    else:
        # If no platform was passed, return all rides
        cursor.execute("SELECT * FROM rides")

    rows = cursor.fetchall()  # Fetch all matching rows
    conn.close()              # Close the database connection

    # Convert each row to a Python dictionary and return as JSON
    rides = [dict(row) for row in rows]
    return {"rides": rides}

@app.get("/summary")  # Creates a GET endpoint at /summary for totals
def get_summary():
    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    cursor = conn.cursor()                  # Create cursor to run SQL

    # Ask SQLite to count rows and sum earnings, fuel cost, and net profit
    cursor.execute("""
        SELECT
            COUNT(*),
            COALESCE(SUM(earnings), 0),
            COALESCE(SUM(fuel_cost), 0),
            COALESCE(SUM(net_profit), 0)
        FROM rides
    """)
    row = cursor.fetchone()  # Grab the single summary row of totals

    conn.close()  # Close the database connection

    # Return the totals neatly as JSON
    return {
        "total_rides": row[0],
        "total_earnings": row[1],
        "total_fuel_cost": row[2],
        "total_net_profit": row[3]
    }

from fastapi import HTTPException  # Lets us send proper error codes like 404 Not Found

@app.delete("/rides/{ride_id}")  # URL takes the ride's ID, e.g., /rides/1
def delete_ride(ride_id: int):
    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    cursor = conn.cursor()                  # Create cursor to run SQL

    # Delete the row whose id matches ride_id
    cursor.execute("DELETE FROM rides WHERE id = ?", (ride_id,))
    deleted_count = cursor.rowcount  # Check how many rows were actually deleted

    conn.commit()  # Save the deletion permanently
    conn.close()   # Close the database connection

    # If no row matched that ID, send back a 404 error
    if deleted_count == 0:
        raise HTTPException(status_code=404, detail=f"Ride {ride_id} not found")

    # Confirm the ride was removed
    return {"message": f"Ride {ride_id} deleted successfully"}

@app.put("/rides/{ride_id}")  # URL takes the ride's ID, e.g., /rides/1
def update_ride(ride_id: int, ride: RideInput):
    # Recalculate net profit using the updated numbers
    net_profit = ride.earnings - ride.fuel_cost

    conn = sqlite3.connect("ridepulse.db")  # Open connection to ridepulse.db
    cursor = conn.cursor()                  # Create cursor to run SQL

    # Update the row whose id matches ride_id
    cursor.execute("""
        UPDATE rides
        SET platform = ?, earnings = ?, fuel_cost = ?, net_profit = ?
        WHERE id = ?
    """, (ride.platform, ride.earnings, ride.fuel_cost, net_profit, ride_id))

    updated_count = cursor.rowcount  # Check if a matching row was actually found
    conn.commit()  # Save the updated values permanently
    conn.close()   # Close the database connection

    # If no row matched that ID, send back a 404 error
    if updated_count == 0:
        raise HTTPException(status_code=404, detail=f"Ride {ride_id} not found")

    # Return the updated ride details
    return {
        "id": ride_id,
        "platform": ride.platform,
        "earnings": ride.earnings,
        "fuel_cost": ride.fuel_cost,
        "net_profit": net_profit
    }