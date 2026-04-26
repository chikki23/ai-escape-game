"""
utils.py — Small helper functions used across the game.
"""

import pygame


def draw_text(screen, text, position, color, font_size=20):
    """Render *text* onto *screen* at the given (x, y) *position*."""
    font = pygame.font.SysFont("Arial", font_size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, position)
