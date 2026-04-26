"""Tests for player.Player (non-graphical checks only)."""
import unittest
from player import Player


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


class TestPlayerMovement(unittest.TestCase):
    def setUp(self):
        self.player = Player([1, 1])
        self.level = MockLevel()

    def test_initial_position(self):
        self.assertEqual(self.player.position, [1, 1])

    def test_direct_position_change(self):
        """Setting position directly should work (no pygame needed)."""
        self.player.position = [2, 2]
        self.assertEqual(self.player.position, [2, 2])

    def test_position_is_list(self):
        """Position must be a mutable list, not a tuple."""
        self.assertIsInstance(self.player.position, list)


if __name__ == "__main__":
    unittest.main()