from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional

@dataclass
class Command:
    timestamp: int          # ms since game start
    piece_id: str
    type: str               # "Move" | "Jump" | …
    params: List            # payload (e.g. ["e2", "e4"])

    def __init__(self, timestamp: int, piece_id: str, params: List):
        self.timestamp = timestamp
        self.piece_id  = piece_id
        self.params    = params
        self.type      = "Jump" if params[0] == params[1] else "Move" 