import sqlite3
def create_database():
    conn = sqlite3.connect("gym.db")
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,fullname TEXT,email TXEXT,password TEXT)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS progress (id INTEGER PRIMARY KEY AUTOINCREMENT,weight REAL)""")

    conn.commit()
    conn.close()

    print("Database Created Successfully ✅")

create_database()