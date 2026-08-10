from dataclasses import dataclass


@dataclass
class Memory:
    id: str
    user_id: str
    text: str
    created_at: str