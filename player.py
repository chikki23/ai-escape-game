"""
player.py — The player character controlled by keyboard input.
"""

import pygame
from config import PLAYER_COLOR, GRID_SIZE


class Player:
    """Grid-based player that moves one cell per input tick."""

    def __init__(self, start_pos):
        self.position = list(start_pos)

    # ── Movement ────────────────────────────────────────────────────
    def handle_movement(self, level):
        """Read arrow-key state and move one cell if the target is walkable."""
        keys = pygame.key.get_pressed()
        x, y = self.position

        if keys[pygame.K_LEFT] and level.is_empty((x - 1, y)):
            self.position[0] -= 1
        elif keys[pygame.K_RIGHT] and level.is_empty((x + 1, y)):
            self.position[0] += 1
        elif keys[pygame.K_UP] and level.is_empty((x, y - 1)):
            self.position[1] -= 1
        elif keys[pygame.K_DOWN] and level.is_empty((x, y + 1)):
            self.position[1] += 1

        # Snap to integer grid to prevent floating-point drift
        self.position[0] = round(self.position[0])
        self.position[1] = round(self.position[1])

    # ── Drawing ─────────────────────────────────────────────────────
    def draw(self, screen):
        """Draw the player as a colored rectangle on the grid."""
        x, y = self.position
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE),
        )
