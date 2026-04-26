"""
main.py — Entry point for **AI Lab Break-In**.

Handles the game loop, menu, HUD (timer + score + level), level
progression, and win/loss screens.
"""

import os
import time
import random

import pygame

from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BG_COLOR,
    START_POS, TOTAL_LEVELS, GUARDS_PER_LEVEL,
    HUD_TEXT_COLOR, HUD_ACCENT_COLOR, OVERLAY_COLOR,
)
from level_manager import load_level
from player import Player
from ai_security import AISecurity

# ── Pygame bootstrap ────────────────────────────────────────────────
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("AI Lab Break-In")


# ── Helper: safe asset loader ───────────────────────────────────────
ASSET_DIR = os.path.join(os.path.dirname(__file__), "assets")


def _load_asset(filename):
    """Load an image from the assets folder (cross-platform)."""
    return pygame.image.load(os.path.join(ASSET_DIR, filename)).convert_alpha()


# ── Random position generator ──────────────────────────────────────
def generate_random_position(level):
    """Return (x, y) on a walkable cell that is NOT the start position."""
    while True:
        x = random.randint(0, len(level.layout[0]) - 1)
        y = random.randint(0, len(level.layout) - 1)
        if level.is_empty((x, y)) and (x, y) != START_POS:
            return x, y


# ── Drawing helpers ─────────────────────────────────────────────────
def draw_menu(scr, play_img, play_rect, quit_img, quit_rect):
    """Render the main-menu screen."""
    scr.fill(BG_COLOR)

    # Title
    title_font = pygame.font.SysFont("Arial", 52, bold=True)
    title = title_font.render("AI Lab Break-In", True, HUD_ACCENT_COLOR)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120))
    scr.blit(title, title_rect)

    # Subtitle
    sub_font = pygame.font.SysFont("Arial", 20)
    sub = sub_font.render("Escape the lab before the AI catches you!", True, HUD_TEXT_COLOR)
    sub_rect = sub.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 70))
    scr.blit(sub, sub_rect)

    # Buttons
    scr.blit(play_img, play_rect)
    scr.blit(quit_img, quit_rect)


def draw_hud(scr, level_num, elapsed, score):
    """Draw the in-game heads-up display (level, timer, score)."""
    font = pygame.font.SysFont("Arial", 18, bold=True)

    # Level indicator (top-left)
    lvl_text = font.render(f"Level {level_num}/{TOTAL_LEVELS}", True, HUD_ACCENT_COLOR)
    scr.blit(lvl_text, (10, SCREEN_HEIGHT - 30))

    # Timer (top-center)
    mins, secs = divmod(int(elapsed), 60)
    timer_text = font.render(f"Time  {mins:02d}:{secs:02d}", True, HUD_TEXT_COLOR)
    timer_rect = timer_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 16))
    scr.blit(timer_text, timer_rect)

    # Score (top-right)
    score_text = font.render(f"Score  {score}", True, HUD_ACCENT_COLOR)
    scr.blit(score_text, (SCREEN_WIDTH - score_text.get_width() - 10, SCREEN_HEIGHT - 30))


def _draw_overlay_text(scr, main_text, main_color, sub_text=None):
    """Semi-transparent overlay with a large message and optional subtitle."""
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY_COLOR)
    scr.blit(overlay, (0, 0))

    font_big = pygame.font.SysFont("Arial", 52, bold=True)
    rendered = font_big.render(main_text, True, main_color)
    scr.blit(rendered, rendered.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60)))

    if sub_text:
        font_sm = pygame.font.SysFont("Arial", 22)
        sub = font_sm.render(sub_text, True, HUD_TEXT_COLOR)
        scr.blit(sub, sub.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 15)))


def draw_game_over(scr):
    _draw_overlay_text(scr, "GAME OVER", (255, 61, 61), "Caught by the AI guards!")


def draw_you_won(scr, final=False):
    if final:
        _draw_overlay_text(scr, "YOU ESCAPED!", (0, 230, 118), "All levels cleared — congratulations!")
    else:
        _draw_overlay_text(scr, "LEVEL CLEAR!", (0, 230, 118), "Get ready for the next challenge…")


def draw_restart_button(scr, text="Restart"):
    """Draw a restart/continue button and return its rect."""
    font = pygame.font.SysFont("Arial", 28, bold=True)
    btn_text = font.render(text, True, (255, 255, 255))
    btn_rect = btn_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
    pygame.draw.rect(scr, (0, 140, 60), btn_rect.inflate(30, 14), border_radius=8)
    scr.blit(btn_text, btn_rect)
    return btn_rect


# ── Score calculator ────────────────────────────────────────────────
def _calc_score(level_num, elapsed):
    """Award more points for faster completion; bonus per level."""
    base = max(0, 1000 - int(elapsed * 10))
    return base + level_num * 500


# ── Main loop ───────────────────────────────────────────────────────
def main():
    # Load button assets
    play_img = _load_asset("play_butt.png")
    quit_img = _load_asset("exit_butt.png")

    btn_w, btn_h = 200, 80
    play_img = pygame.transform.scale(play_img, (btn_w, btn_h))
    quit_img = pygame.transform.scale(quit_img, (btn_w, btn_h))

    play_rect = play_img.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10))
    quit_rect = quit_img.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

    random.seed(time.time_ns())
    clock = pygame.time.Clock()

    # ── State ───────────────────────────────────────────────────────
    running = True
    in_menu = True
    game_over = False
    game_won = False

    current_level_num = 1
    current_level = load_level(current_level_num)
    player = Player(START_POS)
    guards = [
        AISecurity(generate_random_position(current_level))
        for _ in range(GUARDS_PER_LEVEL.get(current_level_num, 3))
    ]

    total_score = 0
    level_start_time = time.time()
    level_elapsed = 0.0

    move_delay = 200  # ms between player moves
    last_move_time = pygame.time.get_ticks()

    # ── Loop ────────────────────────────────────────────────────────
    while running:
        # ---- MENU ----
        if in_menu:
            draw_menu(screen, play_img, play_rect, quit_img, quit_rect)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if play_rect.collidepoint(pos):
                        in_menu = False
                        level_start_time = time.time()
                    elif quit_rect.collidepoint(pos):
                        running = False

        # ---- GAMEPLAY ----
        else:
            screen.fill(BG_COLOR)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # Restart / Next-level button
                if (game_over or game_won) and event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if restart_btn.collidepoint(pos):
                        if game_won and current_level_num < TOTAL_LEVELS:
                            # Advance to next level
                            current_level_num += 1
                            current_level = load_level(current_level_num)
                        elif game_won:
                            # Final win → back to menu
                            in_menu = True
                            current_level_num = 1
                            current_level = load_level(current_level_num)
                            total_score = 0
                        else:
                            # Game-over restart: reset current level only
                            pass  # level stays the same

                        player.position = list(START_POS)
                        guards = [
                            AISecurity(generate_random_position(current_level))
                            for _ in range(GUARDS_PER_LEVEL.get(current_level_num, 3))
                        ]
                        game_over = False
                        game_won = False
                        level_start_time = time.time()

            if not game_over and not game_won:
                level_elapsed = time.time() - level_start_time

                # Player movement (with delay)
                now = pygame.time.get_ticks()
                if now - last_move_time >= move_delay:
                    player.handle_movement(current_level)
                    last_move_time = now

                # Guard AI
                for guard in guards:
                    guard.update(player.position, current_level)
                    if player.position == guard.guard_pos:
                        game_over = True

                # Exit check
                if current_level.is_exit(player.position):
                    earned = _calc_score(current_level_num, level_elapsed)
                    total_score += earned
                    game_won = True

                # Draw world
                current_level.draw(screen)
                player.draw(screen)
                for guard in guards:
                    guard.draw(screen)

                # HUD
                draw_hud(screen, current_level_num, level_elapsed, total_score)

            else:
                # Draw the frozen frame underneath the overlay
                current_level.draw(screen)
                player.draw(screen)
                for guard in guards:
                    guard.draw(screen)
                draw_hud(screen, current_level_num, level_elapsed, total_score)

                if game_over:
                    draw_game_over(screen)
                    restart_btn = draw_restart_button(screen, "Try Again")
                elif game_won:
                    is_final = current_level_num >= TOTAL_LEVELS
                    draw_you_won(screen, final=is_final)
                    btn_label = "Main Menu" if is_final else "Next Level"
                    restart_btn = draw_restart_button(screen, btn_label)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()