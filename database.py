import sqlite3
import random

def init_db():
    conn = sqlite3.connect("potholes.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        ticket_id TEXT PRIMARY KEY,
        location TEXT,
        severity TEXT,
        potholes INTEGER,
        status TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def file_complaint(location, severity, potholes):

    ticket_id = "CHD-" + str(random.randint(1000,9999))

    conn = sqlite3.connect("potholes.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO complaints (ticket_id, location, severity, potholes, status)
    VALUES (?, ?, ?, ?, ?)
    """, (ticket_id, location, severity, potholes, "Pending"))

    conn.commit()
    conn.close()

    return ticket_id