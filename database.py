import sqlite3


class Database:

    def init(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS decisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            decision_number TEXT,
            decision_date TEXT,
            case_number TEXT,
            location TEXT,
            judge TEXT
        )
        """)

        self.connection.commit()

    def insert_document(self, document):

        self.cursor.execute("""
        INSERT INTO decisions (
            decision_number,
            decision_date,
            case_number,
            location,
            judge
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            document.decision_number,
            document.decision_date,
            document.case_number,
            document.location,
            document.judge
        ))

        self.connection.commit()

    def close(self):
        self.connection.close()