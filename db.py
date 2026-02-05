import sqlite3

def connect_db():
    return sqlite3.connect("attendance.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            date TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()

def add_attendance(name, date, status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO attendance (name, date, status) VALUES (?, ?, ?)",
        (name, date, status)
    )

    conn.commit()
    conn.close()

def fetch_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    data = cursor.fetchall()

    conn.close()
    return data

def clear_attendance():
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM attendance")
    
    conn.commit()
    conn.close()



