"""
ai_security.py — AI-controlled security guards that chase the player.

Guards use a simple greedy algorithm to close the distance to the player,
with a configurable jitter probability to introduce unpredictability.
"""

import pygame
import random
from config import SECURITY_COLOR, GRID_SIZE, GUARD_SPEED, GUARD_JITTER


class AISecurity:
    """A single AI guard that patrols the grid and chases the player."""

    def __init__(self, start_pos):
        self.guard_pos = list(start_pos)
        self.color = SECURITY_COLOR
        self.move_counter = 0

    # ── AI Logic ────────────────────────────────────────────────────
    def update(self, player_pos, level):
        """Move one step towards the player every GUARD_SPEED frames.

        With probability GUARD_JITTER the guard picks a random cardinal
        direction instead, making it harder to exploit deterministic paths.
        """
        self.move_counter += 1
        if self.move_counter < GUARD_SPEED:
            return
        self.move_counter = 0

        # Occasionally choose a random direction
        if random.random() < GUARD_JITTER:
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            random.shuffle(directions)
            for dx, dy in directions:
                new_pos = (self.guard_pos[0] + dx, self.guard_pos[1] + dy)
                if level.is_empty(new_pos):
                    self.guard_pos[0], self.guard_pos[1] = new_pos
                    return

        # Greedy: close the larger axis gap first
        dx = player_pos[0] - self.guard_pos[0]
        dy = player_pos[1] - self.guard_pos[1]

        if abs(dx) > abs(dy):
            new_pos = (self.guard_pos[0] + (1 if dx > 0 else -1), self.guard_pos[1])
        else:
            new_pos = (self.guard_pos[0], self.guard_pos[1] + (1 if dy > 0 else -1))

        if level.is_empty(new_pos):
            self.guard_pos[0], self.guard_pos[1] = new_pos

    # ── Drawing ─────────────────────────────────────────────────────
    def draw(self, screen):
        """Render the guard as a colored rectangle."""
        x, y = self.guard_pos
        pygame.draw.rect(
            screen, self.color, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        )