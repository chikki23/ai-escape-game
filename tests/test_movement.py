import unittest
from player import Player

# Define MockLevel for testing
class MockLevel:
    def __init__(self):
        self.layout = [
            "####",
            "#  #",
            "#  #",
            "####"
        ]

    def is_empty(self, pos):
        x, y = int(pos[0]), int(pos[1])
        return self.layout[y][x] == " "

    def is_exit(self, pos):
        x, y = int(pos[0]), int(pos[1])
        return self.layout[y][x] == "E"

# Test cases for player movement
class TestPlayerMovement(unittest.TestCase):
    def setUp(self):
        self.player = Player([1, 1])
        self.level = MockLevel()  # Use MockLevel for testing

    def test_initial_position(self):
        self.assertEqual(self.player.position, [1, 1])

    def test_move_left(self):
        self.player.position = [2, 1]
        self.player.handle_movement(self.level)
        self.assertEqual(self.player.position, [1, 1])

if __name__ == "__main__":
    unittest.main()