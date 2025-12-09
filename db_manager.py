import sqlite3
import pandas as pd

class DatabaseManager:
    def __init__(self, path="platform.db"):
        self.path = path
        self.conn = sqlite3.connect(self.path, check_same_thread=False)
        self.cur = self.conn.cursor()

    def create_tables(self):
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE,
                password_hash BLOB,
                role TEXT
            )
        """)

        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS cyber_incidents(
                id INTEGER PRIMARY KEY,
                category TEXT,
                severity TEXT,
                reported_date TEXT,
                resolved_date TEXT
            )
        """)

        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS it_tickets(
                id INTEGER PRIMARY KEY,
                staff TEXT,
                status TEXT,
                open_date TEXT,
                close_date TEXT
            )
        """)

        self.conn.commit()

    # ---- Generic CRUD ----

    def insert(self, table, data_dict):
        cols = ",".join(data_dict.keys())
        vals = tuple(data_dict.values())
        placeholders = ",".join(["?"] * len(vals))
        self.cur.execute(f"INSERT INTO {table} ({cols}) VALUES ({placeholders})", vals)
        self.conn.commit()

    def read(self, table):
        return pd.read_sql_query(f"SELECT * FROM {table}", self.conn)

    def update(self, table, record_id, updates: dict):
        set_clause = ", ".join([f"{k}=?" for k in updates])
        values = list(updates.values()) + [record_id]
        self.cur.execute(f"UPDATE {table} SET {set_clause} WHERE id=?", values)
        self.conn.commit()

    def delete(self, table, record_id):
        self.cur.execute(f"DELETE FROM {table} WHERE id=?", (record_id,))
        self.conn.commit()
