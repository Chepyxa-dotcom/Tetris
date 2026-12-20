import pygame
import sys

from settings import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BACKGROUND_COLOR,
    FPS,
    WHITE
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

piece_x = 4
piece_y = 0

piece_shape =[
     (0, 0),
     (1, 0),
     (2, 0),
     (1, 1)
]
piece_color = (180, 70, 220)
last_fall=pygame.time.get_ticks()

while running:

    clock.tick(FPS)

    # Обработка событий
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Заливка фона
    screen.fill(BACKGROUND_COLOR)

    current_time=pygame.time.get_ticks()
    if current_time-last_fall>=500:
        piece_y+=1
        last_fall=current_time

        if piece_y>=18:
            piece_y=0

    for row in range(20):
        for col in range(10):
            cell_rect = pygame.Rect(
                250 + col*30,
                70 + row*30,
                30,
                30
            )
            pygame.draw.rect(screen, (40,45,65), cell_rect)
            pygame.draw.rect(screen, (80,85,110), cell_rect,1)

    

    for block_x, block_y in piece_shape:
        cell_rect = pygame.Rect(
            250 + (piece_x + block_x) * 30,
            70 + (piece_y + block_y) * 30,
            30,
            30
        )

        pygame.draw.rect(screen, piece_color, cell_rect)
        pygame.draw.rect(screen, WHITE, cell_rect, 1)

    pygame.display.flip()

# Завершение игры
pygame.quit()
sys.exit()