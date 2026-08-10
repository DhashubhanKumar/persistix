from .database import Database
import uuid
from datetime import datetime


class MemoryStore:
    def __init__(self, user_id: str, db_path: str = "memories.db"):
        self.user_id = user_id
        self.database = Database(db_path)
        self.database.create_tables()

    def remember(self, text: str):
        memory_id = str(uuid.uuid4())
        created_at = datetime.now().isoformat()

        self.database.insert_memory(
            memory_id,
            self.user_id,
            text,
            created_at
        )

    def recall(self):
        return self.database.get_memories(self.user_id)