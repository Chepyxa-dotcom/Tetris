import pygame
import sys

from settings import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BACKGROUND_COLOR,
    FPS,
    WHITE
)


def show_menu(screen, clock):
    menu = True

    title_font = pygame.font.SysFont("Arial", 80, bold=True)
    button_font = pygame.font.SysFont("Arial", 32, bold=True)

    start_button = pygame.Rect(250, 300, 300, 65)
    exit_button = pygame.Rect(250, 400, 300, 65)

    while menu:
        screen.fill(BACKGROUND_COLOR)

        title = title_font.render("TETRIS", True, WHITE)
        title_rect = title.get_rect(
            center=(WINDOW_WIDTH // 2, 170)
        )
        screen.blit(title, title_rect)

        pygame.draw.rect(screen, (40, 180, 90), start_button)
        pygame.draw.rect(screen, WHITE, start_button, 2)

        start_text = button_font.render("НАЧАТЬ ИГРУ", True, WHITE)
        screen.blit(
            start_text,
            start_text.get_rect(center=start_button.center)
        )

        pygame.draw.rect(screen, (180, 60, 60), exit_button)
        pygame.draw.rect(screen, WHITE, exit_button, 2)

        exit_text = button_font.render("ВЫХОД", True, WHITE)
        screen.blit(
            exit_text,
            exit_text.get_rect(center=exit_button.center)
        )

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    return

                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

def show_game_over(screen, clock, score):
    title_font = pygame.font.SysFont("Arial", 65, bold=True)
    button_font = pygame.font.SysFont("Arial", 30, bold=True)
    score_font = pygame.font.SysFont("Arial", 35)

    restart_button = pygame.Rect(250, 400, 300, 65)

    while True:
        screen.fill(BACKGROUND_COLOR)

        title = title_font.render("GAME OVER", True, (255, 60, 60))
        screen.blit(
            title,
            title.get_rect(center=(WINDOW_WIDTH // 2, 200))
        )

        score_text = score_font.render(
            f"СЧЁТ: {score}", True, WHITE
        )
        screen.blit(
            score_text,
            score_text.get_rect(center=(WINDOW_WIDTH // 2, 300))
        )

        pygame.draw.rect(screen, (40, 180, 90), restart_button)
        pygame.draw.rect(screen, WHITE, restart_button, 2)

        restart_text = button_font.render(
            "ИГРАТЬ СНОВА", True, WHITE
        )
        screen.blit(
            restart_text,
            restart_text.get_rect(center=restart_button.center)
        )

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.collidepoint(event.pos):
                    return True

        clock.tick(FPS)