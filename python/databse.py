import sqlite3

class Database:
    def __init__(self, db_name="buttons.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS programs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            path TEXT NOT NULL
        )
        """)
        self.conn.commit()

    def insert(self, nome, path):
        self.cursor.execute(
            "INSERT INTO programs (nome, path) VALUES (?, ?)",
            (nome, path)
        )

        self.conn.commit()

    def close(self):
        self.conn.close()
