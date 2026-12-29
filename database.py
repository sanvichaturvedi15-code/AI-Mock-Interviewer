import sqlite3

# Connect to database
def create_database():

    conn = sqlite3.connect("interviews.db")

    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            subject TEXT,
            level TEXT,
            score INTEGER,
            percentage REAL
        )
    """)

    conn.commit()
    conn.close()

# Save interview result
def save_interview(name, subject, level, score, percentage):

    conn = sqlite3.connect("interviews.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO interviews (name, subject, level, score, percentage)
        VALUES (?, ?, ?, ?, ?)
    """, (name, subject, level, score, percentage))

    conn.commit()
    conn.close()
# Get interview history
def get_interviews():

    conn = sqlite3.connect("interviews.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM interviews ORDER BY id DESC")

    records = cursor.fetchall()

    conn.close()

    return records