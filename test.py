from persistix import MemoryStore


store = MemoryStore("abc123")

store.remember("User prefers Python over JavaScript")

memories = store.recall()

for memory in memories:
    print("ID:", memory.id)
    print("User:", memory.user_id)
    print("Text:", memory.text)
    print("Created:", memory.created_at)