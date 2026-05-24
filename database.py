import sqlite3
import os

DATABASE = 'gym.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    
    # 1. Members
    conn.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            address TEXT,
            age INTEGER,
            gender TEXT,
            join_date DATE NOT NULL
        )
    ''')

    # 2. Trainers
    conn.execute('''
        CREATE TABLE IF NOT EXISTS trainers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            specialization TEXT,
            experience_years INTEGER,
            salary REAL
        )
    ''')

    # 3. Packages
    conn.execute('''
        CREATE TABLE IF NOT EXISTS packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            package_name TEXT NOT NULL,
            duration_days INTEGER NOT NULL,
            price REAL NOT NULL
        )
    ''')

    # 4. Member Packages (history & current)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS member_packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER NOT NULL,
            package_id INTEGER NOT NULL,
            start_date DATE NOT NULL,
            end_date DATE NOT NULL,
            amount_paid REAL NOT NULL,
            status TEXT NOT NULL, -- 'Active' or 'Expired'
            FOREIGN KEY (member_id) REFERENCES members (id),
            FOREIGN KEY (package_id) REFERENCES packages (id)
        )
    ''')

    # 5. Payments
    conn.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER NOT NULL,
            package_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            payment_date DATE NOT NULL,
            payment_mode TEXT NOT NULL, -- 'cash', 'upi', 'card'
            FOREIGN KEY (member_id) REFERENCES members (id),
            FOREIGN KEY (package_id) REFERENCES packages (id)
        )
    ''')

    # Optional: Insert default packages if none exist
    cursor = conn.execute('SELECT COUNT(*) FROM packages')
    count = cursor.fetchone()[0]
    if count == 0:
        conn.execute("INSERT INTO packages (package_name, duration_days, price) VALUES ('Monthly', 30, 1500.00)")
        conn.execute("INSERT INTO packages (package_name, duration_days, price) VALUES ('Quarterly', 90, 4000.00)")
        conn.execute("INSERT INTO packages (package_name, duration_days, price) VALUES ('Yearly', 365, 12000.00)")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")
