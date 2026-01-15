import time
from typing import Tuple, Optional
from Command import Command
from Board import Board

class Physics:
    
    def __init__(self, start_cell: Tuple[int, int],
                 board: Board, speed_m_s: float = 1.0):
        """Initialize physics with starting cell, board, and speed."""
        self.start_cell = start_cell
        self.board = board
        self.speed_m_s = speed_m_s
        self.current_pos: Tuple[float, float] = (0.0, 0.0)
        pass

    def reset(self, cmd: Command):
        """Reset physics state with a new command."""
        self.cmd = cmd
        target_cell: str = cmd.params[1].strip()

        col = ord(target_cell[0].lower()) - ord('a')
        row = 8 - int(target_cell[1])
        self.end_cell = (row, col)
        self.start_time = self._get_time_ms()
        self.current_pos = self._cell_to_meters(self.start_cell)
        pass

    def update(self, now_ms: int) -> Command:
        """Update physics state based on current time."""
        elapsed_sec = (now_ms - self.start_time) / 1000.0

        start_m = self._cell_to_meters(self.start_cell)
        end_m = self._cell_to_meters(self.end_cell)

        dx = end_m[1] - start_m[1]
        dy = end_m[0] - start_m[0]

        distance = (dx**2 + dy**2) ** 0.5
        travel_dist = self.speed_m_s * elapsed_sec

        if travel_dist >= distance:
            self.current_pos = end_m
        else:
            ratio = travel_dist / distance
            self.current_pos = (
                start_m[0] + dy * ratio,
                start_m[1] + dx * ratio
            )
        pass

    def can_be_captured(self) -> bool:
        """Check if this piece can be captured."""
        pass

    def can_capture(self) -> bool:
        """Check if this piece can capture other pieces."""
        pass

    def get_pos(self) -> Tuple[int, int]:
        """
        Current pixel-space upper-left corner of the sprite in world coordinates (in meters).
        """
        y_m, x_m = self.current_pos 

        x_px = int(x_m / self.board.cell_W_m)
        y_px = int(y_m / self.board.cell_H_m)

        return (y_px, x_px)

    # Helper methods

    def _get_time_ms(self) -> int:
        """Get the current game time in milliseconds."""
        return int(time.monotonic() * 1000)
    
    def _cell_to_meters(self, cell: Tuple[int, int]) -> Tuple[float, float]:
        row, col = cell
        return (
            row * self.board.cell_H_m,
            col * self.board.cell_W_m
        )
    
class IdlePhysics(Physics):
    ...

class MovePhysics(Physics):
    ...

