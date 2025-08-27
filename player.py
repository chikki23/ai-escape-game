import pygame
from config import *

class Player:
    def __init__(self, start_pos):
        self.position = list(start_pos)

    def handle_movement(self, level):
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

        # Force snapping to grid to avoid movement errors
        self.position[0] = round(self.position[0])
        self.position[1] = round(self.position[1])

        # Check exit condition with direct comparison
        if level.is_exit(self.position):
            print("🎉 You Escaped! Congrats!")
            # pygame.quit()
            # exit(0)  # <-- Ensure the game exits correctly


    def draw(self, screen):
        x, y = self.position
        pygame.draw.rect(
            screen, PLAYER_COLOR, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        )
