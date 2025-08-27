import unittest
from ai_security import AISecurity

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

# Test cases for AI security
class TestAISecurity(unittest.TestCase):
    def setUp(self):
        self.level = MockLevel()  # Use MockLevel for testing
        self.ai = AISecurity((1, 1))  # Initialize AI at position (1, 1)

    def test_ai_initial_position(self):
        self.assertEqual(self.ai.guard_pos, [1, 1])

    def test_ai_changes_direction(self):
        self.ai.guard_pos = [2, 2]
        self.ai.update((1, 1), self.level)  # Pass MockLevel to update
        self.assertNotEqual(self.ai.guard_pos, [2, 2])  # Ensure AI moves

if __name__ == "__main__":
    unittest.main()