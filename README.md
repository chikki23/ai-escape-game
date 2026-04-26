# 🧪 AI Lab Break-In

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.5%2B-00C853?logo=python&logoColor=white)](https://www.pygame.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **A fast-paced, grid-based escape game powered by AI-driven security guards.**

You're a rogue agent trapped inside a top-secret AI research lab.  
Navigate through increasingly complex mazes, outsmart the patrolling guards,  
and reach the exit — before the AI catches you.

---

## 📸 Screenshots

![Main Menu](screenshots/menu.png)
![Gameplay](screenshots/gameplay.png)
![Gameplay](screenshots/gameover.png)
![Victory Screen](screenshots/win_screen.png)


##  Features

| Feature | Description |
|---------|-------------|
| **3 Progressively Harder Levels** | Open corridors → tight mazes → full labyrinth |
| **AI-Powered Guards** | Greedy pathfinding with random jitter for unpredictable patrols |
| **Live HUD** | Real-time timer, score tracker, and level indicator |
| **Score System** | Earn points for speed — faster escapes = higher score |
| **Menu & Restart Flow** | Clean main menu, per-level restart, and final victory screen |
| **Cross-Platform** | Runs on Windows, macOS, and Linux |

---

## 🎮 How to Play

| Key | Action |
|-----|--------|
| `↑` | Move up |
| `↓` | Move down |
| `←` | Move left |
| `→` | Move right |

- **Green square** = You (the player)
- **Red squares** = AI security guards
- **Blue square** = Exit — reach it to clear the level!
- **Grey blocks** = Walls — can't walk through them

> **Tip:** Guards have a chance to move randomly each tick.  
> Use that to your advantage and slip past them!

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+**
- **pip** (comes with Python)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ai-escape-game.git
cd ai-escape-game

# 2. (Optional) Create a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the Game

```bash
python main.py
```

---

## 📁 Project Structure

```
ai-escape-game/
├── main.py              # Game loop, menu, HUD, level progression
├── config.py            # All tuneable constants (colors, speeds, grid)
├── player.py            # Player class — movement & rendering
├── ai_security.py       # AISecurity class — guard AI with jitter
├── level_manager.py     # Level class + 3 maze layouts
├── utils.py             # Small helper functions
│
├── assets/
│   ├── play_butt.png    # Play button image
│   ├── exit_butt.png    # Quit button image
│   ├── ascii_art.py     # ASCII art for objects (unused/decorative)
│   └── lab_layouts.txt  # Reference layout sketch
│
├── data/
│   └── player_progress.json   # Persistent progress (future use)
│
├── tests/
│   ├── __init__.py
│   ├── test_ai.py       # Unit tests for guard AI
│   └── test_movement.py # Unit tests for player movement
│
├── requirements.txt     # Python dependencies
├── LICENSE              # MIT License
├── .gitignore
└── README.md            # ← You are here
```

---

## 🤖 How the AI Works

Each guard follows a **greedy chase algorithm**:

1. Every `GUARD_SPEED` frames, the guard gets a turn.
2. With probability `GUARD_JITTER` (default 25 %), it picks a **random** walkable direction — this prevents exploiting deterministic paths.
3. Otherwise it closes the **larger axis gap** first (Manhattan-style pursuit).
4. If the chosen cell is a wall, the guard stays put.

You can tweak `GUARD_SPEED` and `GUARD_JITTER` in `config.py` to adjust difficulty.

---

## 🧪 Running Tests

```bash
# From the project root
python -m pytest tests/ -v
```

Or with unittest directly:

```bash
python -m unittest discover -s tests -v
```

---

## 🛠️ Configuration

All game settings live in **`config.py`**. Key knobs:

| Constant | Default | Description |
|----------|---------|-------------|
| `SCREEN_WIDTH` / `SCREEN_HEIGHT` | 800 × 480 | Window size in pixels |
| `GRID_SIZE` | 20 | Pixel size of each cell |
| `FPS` | 30 | Target frame rate |
| `GUARD_SPEED` | 10 | Frames between guard moves (↑ = slower) |
| `GUARD_JITTER` | 0.25 | Probability of random guard move (0–1) |
| `TOTAL_LEVELS` | 3 | Number of levels in the game |

---

## 🗺️ Roadmap

- [ ] Sprite-based art (replace colored rectangles)
- [ ] Sound effects & background music
- [ ] Multiple difficulty presets (Easy / Normal / Hard)
- [ ] Save & load progress from `data/player_progress.json`
- [ ] Procedurally generated mazes
- [ ] Leaderboard / high-score persistence

---

## 🤝 Contributing

Contributions are welcome! To get started:

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a **Pull Request**

Please make sure tests pass before submitting.

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Made with 🐍 Python & 🎮 Pygame
</p>
