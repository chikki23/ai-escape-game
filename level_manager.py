"""
level_manager.py — Level definitions and the Level class.

Each level is a list of strings where:
    '#' = wall   ' ' = walkable   'E' = exit
Levels get progressively harder (more walls, tighter corridors).
"""

import pygame
from config import WALL, EXIT, GRID_SIZE, WALL_COLOR, EXIT_COLOR, TOTAL_LEVELS


class Level:
    """Represents a single maze level on a character grid."""

    def __init__(self, layout):
        self.layout = layout

    # ── Queries ─────────────────────────────────────────────────────
    def is_empty(self, pos):
        """Return True if *pos* (x, y) is walkable (empty or exit)."""
        x, y = int(pos[0]), int(pos[1])
        if 0 <= y < len(self.layout) and 0 <= x < len(self.layout[y]):
            return self.layout[y][x] in (" ", "E")
        return False

    def is_exit(self, pos):
        """Return True if *pos* (x, y) is the exit tile."""
        x, y = int(pos[0]), int(pos[1])
        if 0 <= y < len(self.layout) and 0 <= x < len(self.layout[y]):
            return self.layout[y][x] == "E"
        return False

    # ── Drawing ─────────────────────────────────────────────────────
    def draw(self, screen):
        """Draw every wall and exit tile on *screen*."""
        for y, row in enumerate(self.layout):
            for x, cell in enumerate(row):
                rect = (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                if cell == WALL:
                    pygame.draw.rect(screen, WALL_COLOR, rect)
                elif cell == EXIT:
                    pygame.draw.rect(screen, EXIT_COLOR, rect)


# ── Level Layouts ───────────────────────────────────────────────────

_LAYOUTS = {
    # Level 1 — Introduction: open space, few walls
    1: [
        "########################################",
        "#                                      #",
        "#  ##    #         #                   #",
        "#  ##    #         #                   #",
        "#        #         #        E          #",
        "#        ######    #                   #",
        "#                  #                   #",
        "#  ##    #         #                   #",
        "#  ##    #         #                   #",
        "#                                      #",
        "#        #    ######                   #",
        "#        #                             #",
        "#                  #                   #",
        "#  ##    #         #                   #",
        "#  ##    #         #                   #",
        "#                                      #",
        "#        #         #                   #",
        "#        #         #                   #",
        "#                  #                   #",
        "#                                      #",
        "#  ##    #    ######                   #",
        "#  ##    #                             #",
        "#                                      #",
        "########################################",
    ],

    # Level 2 — Corridors: tighter paths, more obstacles
    2: [
        "########################################",
        "#       #           #                  #",
        "#  ###  #  ###  ##  #  ##  ###  ##  #  #",
        "#       #       #      #       #       #",
        "#  ###  ####  ###  ##  #  ##  ###  ##  #",
        "#          #           #   #       #   #",
        "#  ###  #  ###  ##  ####  ##  ###  #   #",
        "#       #       #      #       #       #",
        "#  ###  ####  ###  ##  #  ##  ###  ##  #",
        "#          #           #   #       #   #",
        "#  ###  #  #    ##  #  #  ##       #   #",
        "#       #       #      #       #       #",
        "#  ###  ####  ###  ##  ####  ###  ##   #",
        "#                      #       #       #",
        "#  ###  #  ###  ##  #  #  ##  ###  #   #",
        "#       #       #      #       #       #",
        "#  ###  ####  ###  ##  #  ##  ###  ##  #",
        "#          #           #   #       #   #",
        "#  ###  #  ###  ##  #  #  ##  ###  #   #",
        "#       #       #      #       #       #",
        "#  ###  ####  ###  ##  #  ##  ###  ##  #",
        "#          #           #   #       #   #",
        "#                                    E #",
        "########################################",
    ],

    # Level 3 — Labyrinth: dense maze, one narrow path to exit
    3: [
        "########################################",
        "#     #       #       #     #          #",
        "# ### # ##### # ##### # ### # ######## #",
        "# #   #     # #     # # #   #        # #",
        "# # ##### # # ##### # # # ########## # #",
        "#       # # #       # # #            # #",
        "####### # # ####### # # # ########## # #",
        "#       # #       # # # #       #    # #",
        "# ####### ####### # # # # ##### # #### #",
        "#               # # # # #     # #      #",
        "# ############# # # # # ##### # ###### #",
        "#             # # # #       # #        #",
        "# ########### # # # ####### # ######## #",
        "# #         # # # #       # #        # #",
        "# # ####### # # # ####### # ######## # #",
        "#   #     # # # #       #          # # #",
        "##### ### # # # ####### ########## # # #",
        "#     #   # # #       #            # # #",
        "# ##### ### # ####### # ############ # #",
        "#           #       # #              # #",
        "# ################### ############### #",
        "#                                      #",
        "#                                    E #",
        "########################################",
    ],
}


def load_level(level_num):
    """Return a Level for *level_num* (1-based). Clamps to valid range."""
    level_num = max(1, min(level_num, TOTAL_LEVELS))
    return Level(_LAYOUTS[level_num])
