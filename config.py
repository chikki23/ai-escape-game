"""
config.py — Central configuration for AI Lab Break-In.

All game constants (screen, grid, colors, gameplay tuning) live here
so they can be tweaked in one place.
"""

# ── Screen / Grid ──────────────────────────────────────────────────
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 480
GRID_SIZE = 20
FPS = 30
BG_COLOR = (10, 10, 18)          # Near-black with a blue tint

# ── Player ─────────────────────────────────────────────────────────
PLAYER_COLOR = (0, 230, 118)     # Vivid green
START_POS = (1, 1)

# ── AI Security Guards ─────────────────────────────────────────────
SECURITY_COLOR = (255, 61, 61)   # Bright red
GUARD_SPEED = 10                 # Frames between guard moves (higher = slower)
GUARD_JITTER = 0.25              # Probability of a random move (0–1)

# ── Level Geometry Symbols ──────────────────────────────────────────
WALL = "#"
EXIT = "E"
EMPTY = " "
PLAYER = "P"

# ── UI / HUD Colors ────────────────────────────────────────────────
WALL_COLOR = (55, 55, 75)        # Dark grey-blue walls
EXIT_COLOR = (0, 120, 255)       # Bright blue exit
HUD_TEXT_COLOR = (200, 200, 220) # Light grey for HUD text
HUD_ACCENT_COLOR = (0, 200, 255) # Cyan accent for timer / score
OVERLAY_COLOR = (0, 0, 0, 160)  # Semi-transparent black overlay

# ── Levels ──────────────────────────────────────────────────────────
TOTAL_LEVELS = 3
GUARDS_PER_LEVEL = {1: 3, 2: 4, 3: 5}
