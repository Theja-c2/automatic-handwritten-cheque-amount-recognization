import sqlite3

DB_NAME = "cheque.db"

def get_db_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_table():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS cheque_details (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        payee_name TEXT,
        cheque_number TEXT,
        amount_in_numbers REAL,
        amount_in_words TEXT,
        account_number TEXT,
        bank_name TEXT,
        branch TEXT,
        micr_code TEXT,
        ifsc_code TEXT,
        date TEXT,
        signature_name TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_cheque_details(data):
    create_table()  # ✅ GUARANTEED TABLE CREATION

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO cheque_details (
        payee_name,
        cheque_number,
        amount_in_numbers,
        amount_in_words,
        account_number,
        bank_name,
        branch,
        micr_code,
        ifsc_code,
        date,
        signature_name
    ) VALUES (?,?,?,?,?,?,?,?,?,?,?)
    """, tuple(data.values()))

    conn.commit()
    conn.close()

def fetch_cheque_details():
    create_table()  # ✅ SAFE FOR ANALYTICS PAGE

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM cheque_details")
    rows = cur.fetchall()

    conn.close()
    return rows
