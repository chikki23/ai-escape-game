import pygame
from config import *
from level_manager import load_level
from player import Player
from ai_security import AISecurity
import random
# Initialize Pygame
pygame.init()

# Set up the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("AI Lab Break-In")

# Load initial level
# current_level = load_level(1)
# player = Player(START_POS)
# guards = [AISecurity((5, 3)), AISecurity((2, 8)), AISecurity((10, 6))]  # Multiple guards added

def generate_random_position(level):
    """Generate a random position on an empty cell in the level."""
    while True:
        x = random.randint(0, len(level.layout[0]) - 1)  # Random x within level width
        y = random.randint(0, len(level.layout) - 1)    # Random y within level height
        if level.is_empty((x, y)):  # Ensure the cell is empty
            return x, y
        
def draw_menu(screen, play_button_image, play_button_rect, quit_button_image, quit_button_rect):
    screen.fill(BG_COLOR)  # Clear the screen with the background color

    # Draw the title
    title_font = pygame.font.SysFont("Arial", 50)
    title_text = title_font.render("AI Lab Break-In", True, (255, 255, 255))  # White text
    title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
    screen.blit(title_text, title_rect)

    # Draw the "Play" button
    screen.blit(play_button_image, play_button_rect)

    # Draw the "Quit" button
    screen.blit(quit_button_image, quit_button_rect)

def draw_restart_button(screen):
    font = pygame.font.SysFont("Arial", 30)
    button_text = font.render("Restart", True, (255, 255, 255))
    button_rect = button_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    pygame.draw.rect(screen, (0, 128, 0), button_rect.inflate(20, 10))  # Green button
    screen.blit(button_text, button_rect)
    return button_rect

def draw_game_over(screen):
    font = pygame.font.SysFont("Arial", 50)
    game_over_text = font.render("Game Over", True, (255, 0, 0))
    game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
    screen.blit(game_over_text, game_over_rect)
    
def draw_you_won(screen):
    # Draw a semi-transparent background
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)  # Use SRCALPHA for transparency
    overlay.fill((0, 0, 0, 128))  # Black with 50% opacity (RGBA)
    screen.blit(overlay, (0, 0))  # Draw the overlay on the screen

    # Draw "You Won" text
    font = pygame.font.SysFont("Arial", 50)  # Use a system font
    you_won_text = font.render("Congrats! You Won!", True, (0, 255, 0))  # Green text
    you_won_rect = you_won_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))  # Center the text
    screen.blit(you_won_text, you_won_rect)  # Draw the text on the screen
    

# Main game loop
import time  # Import the time module

def main():
    # Load button images
    play_button_image = pygame.image.load("assets\play_butt.png").convert_alpha()
    quit_button_image = pygame.image.load("assets\exit_butt.png").convert_alpha()

    # Get button rectangles for click detection
    # Resize button images
    button_width, button_height = 200, 80  # Set your desired width and height
    play_button_image = pygame.transform.scale(play_button_image, (button_width, button_height))
    quit_button_image = pygame.transform.scale(quit_button_image, (button_width, button_height))

    # Get button rectangles for click detection
    play_button_rect = play_button_image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    quit_button_rect = quit_button_image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120))

    random.seed(time.time_ns())  # Use nanoseconds for better randomness
    clock = pygame.time.Clock()
    running = True
    move_delay = 200  # Delay in milliseconds (adjust this value to control sensitivity)
    in_menu = True  # Start in the menu state
    game_over = False
    game_won = False

    # Load initial level
    current_level = load_level(1)
    player = Player(START_POS)

    # Initialize guards with random positions
    guards = [AISecurity(generate_random_position(current_level)) for _ in range(3)]  # 3 guards

    # Initialize last_move_time before the main loop
    last_move_time = pygame.time.get_ticks()

    while running:
        if in_menu:
            # Draw the menu and handle interactions
            draw_menu(screen, play_button_image, play_button_rect, quit_button_image, quit_button_rect)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # Handle mouse click for menu buttons
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    if play_button_rect.collidepoint(mouse_pos):
                        in_menu = False  # Start the game
                    elif quit_button_rect.collidepoint(mouse_pos):
                        running = False  # Quit the game

        else:
            # Handle the game logic
            screen.fill(BG_COLOR)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # Handle mouse click for restart button
                if (game_over or game_won) and event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    if restart_button.collidepoint(mouse_pos):
                        # Reset game state
                        player.position = list(START_POS)
                        guards = [AISecurity(generate_random_position(current_level)) for _ in range(3)]  # Reset guards
                        game_over = False
                        game_won = False

            if not game_over and not game_won:
                # Add delay to player movement
                current_time = pygame.time.get_ticks()
                if current_time - last_move_time >= move_delay:
                    player.handle_movement(current_level)
                    last_move_time = current_time  # Update the last move time

                # Update AI guards and check for collisions
                for guard in guards:
                    guard.update(player.position, current_level)

                    # Check if caught by any guard
                    if player.position == guard.guard_pos:
                        print("Caught by AI! Game Over.")
                        game_over = True

                # Check if player reaches the exit
                if current_level.is_exit(player.position):
                    print("🎉 You Escaped! Congrats!")
                    game_won = True

                # Draw game elements
                current_level.draw(screen)
                player.draw(screen)
                for guard in guards:
                    guard.draw(screen)

            else:
                if game_over:
                    # Draw "Game Over" message and restart button
                    draw_game_over(screen)
                elif game_won:
                    # Draw "You Won" message and restart button
                    draw_you_won(screen)
                restart_button = draw_restart_button(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()

    