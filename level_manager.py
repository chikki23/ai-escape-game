import pygame
from config import *

class Level:
    def __init__(self, layout):
        self.layout = layout

    def draw(self, screen):
        for y, row in enumerate(self.layout):
            for x, cell in enumerate(row):
                if cell == WALL:
                    pygame.draw.rect(
                        screen, (100, 100, 100), (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                    )
                elif cell == EXIT:
                    pygame.draw.rect(
                        screen, (0, 0, 255), (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                    )

    def is_empty(self, pos):
        x, y = int(pos[0]), int(pos[1])
        return self.layout[y][x] == " " or self.layout[y][x] == "E"  # Allow movement into exit

    def is_exit(self, pos):
        x, y = int(pos[0]), int(pos[1])  # Ensure integer check
        if 0 <= y < len(self.layout) and 0 <= x < len(self.layout[y]):
            return self.layout[y][x] == "E"
        return False



def load_level(level_num):
    if level_num == 1:
        layout = [
            "##########################",
            "#                        #",
            "#  #    #       #        #",
            "#  #    #       #        #",
            "#       #       #    E   #",
            "#       ######  #        #",
            "#               #        #",
            "#  #    #       #        #",
            "#  #    #       #        #",
            "#                        #",
            "##########################",
        ]
    return Level(layout)
