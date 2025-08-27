import pygame

def draw_text(screen, text, position, color, font_size=20):
    font = pygame.font.SysFont("Arial", font_size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, position)
