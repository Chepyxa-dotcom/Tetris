import pygame
import sys

from settings import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BACKGROUND_COLOR,
    FPS
)

# Инициализация Pygame
pygame.init()

# Создание игрового окна
screen = pygame.display.set_mode(
    (WINDOW_WIDTH, WINDOW_HEIGHT)
)

# Название игры
pygame.display.set_caption("Tetris")

# Игровые часы
clock = pygame.time.Clock()

# Главный игровой цикл
running = True

while running:

    clock.tick(FPS)

    # Обработка событий
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Заливка фона
    screen.fill(BACKGROUND_COLOR)

    # Обновление экрана
    pygame.display.flip()

# Завершение игры
pygame.quit()
sys.exit()