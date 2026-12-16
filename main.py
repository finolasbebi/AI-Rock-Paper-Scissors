import pygame
import sys

from ai_model import AIPlayer
from game_logic import check_winner

# Initialize Pygame
pygame.init()

# Game window
WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Rock Paper Scissors")

clock = pygame.time.Clock()

# Colors
result_alpha = 255
BG = (25, 25, 45)
WHITE = (255, 255, 255)
PURPLE = (130, 90, 220)
BLUE = (65, 140, 230)
GREEN = (50, 190, 120)
RED = (220, 75, 85)
GRAY = (100, 100, 120)

# Fonts
title_font = pygame.font.SysFont("arial", 38, bold=True)
font = pygame.font.SysFont("arial", 25)
small_font = pygame.font.SysFont("arial", 20)

# Game data
game_history = []
ai = AIPlayer()

player_score = 0
ai_score = 0
draw_score = 0

player_move = "None"
ai_move = "None"
result = "Choose your move!"

# Draw text function
def draw_text(text, font, color, x, y):

    image = font.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


# Button function
def draw_button(text, rect, color):

    mouse = pygame.mouse.get_pos()

    button_color = color

    if rect.collidepoint(mouse):
        button_color = tuple(min(c + 25, 255) for c in color)

    pygame.draw.rect(
        screen,
        button_color,
        rect,
        border_radius=12
    )

    draw_text(text, font, WHITE,
              rect.centerx, rect.centery)


# Play game function
def play_game(move):

    global player_score, ai_score
    global draw_score, player_move
    global ai_move, result

    player_move = move

    ai_move = ai.get_ai_move()

    result = check_winner(player_move, ai_move)

    if result == "Win":
        player_score += 1

    elif result == "Lose":
        ai_score += 1

    else:
        draw_score += 1
        global result_alpha
    result_alpha = 255
    ai.learn(player_move)

game_history.append({
    "player": player_move,
    "ai": ai_move,
    "result": result
})


# Reset function
def reset_game():
    game_history.clear()
    global ai, player_score, ai_score
    global draw_score, player_move
    global ai_move, result

    ai = AIPlayer()

    player_score = 0
    ai_score = 0
    draw_score = 0

    player_move = "None"
    ai_move = "None"
    result = "Choose your move!"

def get_win_percentage():

    total = player_score + ai_score + draw_score

    if total == 0:
        return 0

    return (player_score / total) * 100


# Buttons
rock_button = pygame.Rect(90, 380, 210, 65)
paper_button = pygame.Rect(345, 380, 210, 65)
scissors_button = pygame.Rect(600, 380, 210, 65)

restart_button = pygame.Rect(300, 520, 140, 55)
exit_button = pygame.Rect(470, 520, 140, 55)


# Main game loop
running = True

while running:

    screen.fill(BG)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if rock_button.collidepoint(event.pos):
                    play_game("rock")

                elif paper_button.collidepoint(event.pos):
                    play_game("paper")

                elif scissors_button.collidepoint(event.pos):
                    play_game("scissors")

                elif restart_button.collidepoint(event.pos):
                    reset_game()

                elif exit_button.collidepoint(event.pos):
                    running = False

    # Title
    draw_text(
        "AI ROCK PAPER SCISSORS",
        title_font,
        WHITE,
        WIDTH // 2,
        55
    )

    draw_text(
        "Player vs Artificial Intelligence",
        small_font,
        GRAY,
        WIDTH // 2,
        100
    )

    # Player and AI panels
    pygame.draw.rect(
        screen, BLUE,
        (100, 145, 300, 155),
        border_radius=15
    )

    pygame.draw.rect(
        screen, PURPLE,
        (500, 145, 300, 155),
        border_radius=15
    )

    draw_text("PLAYER", font, WHITE, 250, 180)
    draw_text("AI COMPUTER", font, WHITE, 650, 180)

    draw_text(
        player_move.upper(),
        title_font,
        WHITE,
        250, 245
    )

    draw_text(
        ai_move.upper(),
        title_font,
        WHITE,
        650, 245
    )

    # Result
    draw_text(
        result,
        title_font,
        GREEN if result == "Win"
        else RED if result == "Lose"
        else WHITE,
        WIDTH // 2,
        335
    )

    # Move buttons
    draw_button("ROCK", rock_button, BLUE)
    draw_button("PAPER", paper_button, GREEN)
    draw_button("SCISSORS", scissors_button, RED)

    # Scoreboard
    draw_text(
        f"Player: {player_score}   AI: {ai_score}   Draw: {draw_score}",
        font,
        WHITE,
        WIDTH // 2,
        475
    )
    percentage = get_win_percentage()

    draw_text(
         f"Win Rate: {percentage:.1f}%",
         small_font,
         WHITE,
         WIDTH // 2,
         495
    )

    # Other buttons
    draw_button("RESTART", restart_button, PURPLE)
    draw_button("EXIT", exit_button, GRAY)

    # Update display
    result_alpha = max(100, result_alpha - 3)
    pygame.display.flip()

    clock.tick(60)


pygame.quit()
sys.exit()