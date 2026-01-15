import time
import pytest
from Physics import Physics
from Command import Command
from Board import Board


class FakeImg:
    def clone(self):
        return FakeImg()


@pytest.fixture
def board():
    return Board(
        cell_H_pix=100,
        cell_W_pix=100,
        cell_H_m=1,
        cell_W_m=1,
        W_cells=8,
        H_cells=8,
        img=FakeImg()
    )

@pytest.fixture
def physics(board):
    return Physics(start_cell=(6, 4), board=board, speed_m_s=1.0)

def test_reset_sets_end_cell_correctly(physics):
    cmd = Command(timestamp=0, piece_id="QW", params=["e2", "e4"])
    physics.reset(cmd)
    assert physics.end_cell == (4, 4)

def test_current_pos_initializes_to_start(physics):
    cmd = Command(timestamp=0, piece_id="QW", params=["e2", "e4"])
    physics.reset(cmd)
    assert physics.current_pos == (6, 4)

def test_update_advances_position(physics):
    cmd = Command(timestamp=0, piece_id="QW", params=["e2", "e4"])
    physics.reset(cmd)
    t0 = physics._get_time_ms()
    physics.update(t0 + 1000)
    y, x = physics.current_pos
    assert y < 6
    assert x == 4

def test_update_reaches_destination(physics):
    cmd = Command(timestamp=0, piece_id="QW", params=["e2", "e4"])
    physics.reset(cmd)
    t0 = physics._get_time_ms()
    physics.update(t0 + 3000)
    assert physics.current_pos == (4, 4)

def test_get_pos_returns_correct_pixel_coordinates(physics):
    cmd = Command(timestamp=0, piece_id="QW", params=["e2", "e4"])
    physics.reset(cmd)
    physics.update(physics._get_time_ms() + 3000)
    y_px, x_px = physics.get_pos()
    assert (y_px, x_px) == (4, 4)
