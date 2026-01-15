# Moves.py  – drop-in replacement
import pathlib
from typing import List, Tuple
class Moves:

    def __init__(self, txt_path: pathlib.Path, dims: Tuple[int, int]):
        """Initialize moves with rules from text file and board dimensions."""
        self.dims = dims
        self.moves = {}  # (delta_row, delta_col) -> tag

        moves_file = txt_path
        if not moves_file.exists():
            return

        with moves_file.open() as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                move_code, *move_tags = line.split(":")
                delta_row, delta_col= map(int, move_code.strip().split(",")) 
                tag = move_tags[0].strip() if move_tags else ""

                self.moves[(delta_row, delta_col)] = tag

    def _is_valid(self, r: int, c: int) -> bool:
        """Check if the position (r, c) is within board dimensions."""
        return 0 <= r < self.dims[0] and 0 <= c < self.dims[1]
    
    def get_moves(self, r: int, c: int) -> List[Tuple[int, int]]:
        """Get all possible moves from a given position."""
        possible_moves: List[Tuple[int, int]] = []
        for delta_row, delta_col in self.moves.keys():
            new_r, new_c = r + delta_row, c + delta_col
            if self._is_valid(new_r, new_c):
                possible_moves.append((new_r, new_c))

        return possible_moves


