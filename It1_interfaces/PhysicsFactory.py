from Board import Board
from Physics import Physics


class PhysicsFactory:      # very light for now
    def __init__(self, board: Board): 
        """Initialize physics factory with board."""
        self.board = board
        pass
        
    def create(self, start_cell, cfg) -> Physics:
        """Create a physics object with the given configuration."""
        cfg = cfg or {}
        return Physics(start_cell, self.board, cfg.get("speed_m_per_sec", 1.0))
        pass 