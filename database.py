import sqlite3

def get_connection():
    return sqlite3.connect("bank.db")

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
        acc_no INTEGER PRIMARY KEY,
        username TEXT,
        balance REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        acc_no INTEGER,
        type TEXT,
        amount REAL,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()
