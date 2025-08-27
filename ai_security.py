import pygame
import random
from config import *

class AISecurity:
    def __init__(self, start_pos):
        self.guard_pos = list(start_pos)
        self.color = SECURITY_COLOR
        self.move_counter = 0

    def update(self, player_pos, level):
        self.move_counter += 1
        if self.move_counter >= GUARD_SPEED:
            self.move_counter = 0

            # Simple pathfinding towards the player
            dx = player_pos[0] - self.guard_pos[0]
            dy = player_pos[1] - self.guard_pos[1]

            if abs(dx) > abs(dy):
                new_pos = (self.guard_pos[0] + (1 if dx > 0 else -1), self.guard_pos[1])
            else:
                new_pos = (self.guard_pos[0], self.guard_pos[1] + (1 if dy > 0 else -1))

            if level.is_empty(new_pos):
                self.guard_pos[0], self.guard_pos[1] = new_pos

    def draw(self, screen):
        x, y = self.guard_pos
        pygame.draw.rect(
            screen, self.color, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        )