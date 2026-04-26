"""Tests for ai_security.AISecurity."""
import unittest
from ai_security import AISecurity
from config import GUARD_SPEED


class MockLevel:
    def __init__(self):
        self.layout = [
            "####",
            "#  #",
            "#  #",
            "####",
        ]

    def is_empty(self, pos):
        x, y = int(pos[0]), int(pos[1])
        if 0 <= y < len(self.layout) and 0 <= x < len(self.layout[y]):
            return self.layout[y][x] == " "
        return False

    def is_exit(self, pos):
        x, y = int(pos[0]), int(pos[1])
        if 0 <= y < len(self.layout) and 0 <= x < len(self.layout[y]):
            return self.layout[y][x] == "E"
        return False


class TestAISecurity(unittest.TestCase):
    def setUp(self):
        self.level = MockLevel()
        self.ai = AISecurity((1, 1))

    def test_ai_initial_position(self):
        self.assertEqual(self.ai.guard_pos, [1, 1])

    def test_ai_changes_direction(self):
        """Guard should move after GUARD_SPEED update() calls."""
        self.ai.guard_pos = [2, 2]
        # Pump enough updates for the guard to actually take a step
        for _ in range(GUARD_SPEED):
            self.ai.update((1, 1), self.level)
        self.assertNotEqual(self.ai.guard_pos, [2, 2])

    def test_ai_stays_on_wall(self):
        """Guard should not walk through walls."""
        self.ai.guard_pos = [1, 1]
        # Target is at (0, 0) which is a wall — guard should NOT move there
        for _ in range(GUARD_SPEED):
            self.ai.update((0, 0), self.level)
        self.assertNotEqual(self.ai.guard_pos, [0, 0])


if __name__ == "__main__":
    unittest.main()