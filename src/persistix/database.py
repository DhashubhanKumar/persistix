from persistix.models import Memory
import sqlite3


class Database:
    def __init__(self, db_path: str):
        self.connection = sqlite3.connect(db_path)

    def create_tables(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        self.connection.commit()

    def insert_memory(
        self,
        memory_id: str,
        user_id: str,
        text: str,
        created_at: str
    ):
        self.connection.execute(
            """
            INSERT INTO memories (id, user_id, text, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (memory_id, user_id, text, created_at)
        )

        self.connection.commit()

    def get_memories(self, user_id: str):
        cursor = self.connection.execute(
            """
            SELECT id, user_id, text, created_at
            FROM memories
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (user_id,)
        )

        rows = cursor.fetchall()

        return [
            Memory(
                id=row[0],
                user_id=row[1],
                text=row[2],
                created_at=row[3]
            )
            for row in rows
        ]