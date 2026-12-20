import pygame
import sys
import random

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
piece_pixel_y = 0.0
fall_speed = 90

SHAPES = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (1, 0), (2, 0), (1, 1)],
    [(0, 0), (0, 1), (0, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (0, 2)],
    [(1, 0), (2, 0), (0, 1), (1, 1)],
    [(0, 0), (1, 0), (1, 1), (2, 1)]
]

COLORS = [
    (0, 220, 220),
    (240, 220, 0),
    (180, 70, 220),
    (255, 140, 0),
    (50, 80, 230),
    (50, 220, 80),
    (230, 50, 50)
]

piece_index = random.randrange(len(SHAPES))
piece_shape = SHAPES[piece_index]
piece_color = COLORS[piece_index]

last_fall=pygame.time.get_ticks()
locked_blocks=[]
score = 0
def can_move(x,y,shape):
    for block_x, block_y in shape:
        new_x=x+block_x
        new_y=y+block_y

        if new_x<0 or new_x>=10:
            return False
        if new_y>=20:
            return False
        for locked_x,locked_y,color in locked_blocks:
            if new_x==locked_x and new_y==locked_y:
                return False
    return True        
def clear_lines():
    global locked_blocks, score

    new_blocks = []
    cleared = 0

    for y in range(19, -1, -1):
        row = [block for block in locked_blocks if block[1] == y]

        if len(set(block[0] for block in row)) == 10:
            cleared += 1
        else:
            for x, block_y, color in row:
                new_blocks.append((x, block_y + cleared, color))

    locked_blocks = new_blocks
    points = [0, 100, 300, 500, 800]
    score += points[cleared]
while running:

    clock.tick(FPS)

    # Обработка событий
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                if can_move(piece_x + 1, piece_y, piece_shape):
                    piece_x += 1

            if event.key == pygame.K_LEFT:
                if can_move(piece_x - 1, piece_y, piece_shape):
                    piece_x -= 1

            if event.key == pygame.K_UP:
                rotated_shape = [(block_y, -block_x) for block_x, block_y in piece_shape]
                min_x = min(x for x, y in rotated_shape)
                min_y = min(y for x, y in rotated_shape)
                rotated_shape=[
                    (x - min_x, y - min_y)
                    for x, y in rotated_shape
                ]
                    

                if can_move(piece_x, piece_y, rotated_shape):
                     piece_shape = rotated_shape
            

    # Заливка фона
    screen.fill(BACKGROUND_COLOR)

    current_time=pygame.time.get_ticks()
    current_time = pygame.time.get_ticks()
    delta_time = clock.get_time() / 1000

    if can_move(piece_x, piece_y + 1, piece_shape):
        piece_pixel_y += fall_speed * delta_time

        while piece_pixel_y >= 30:
            piece_pixel_y -= 30
            piece_y += 1
    else:
        piece_pixel_y = 0

        for block_x, block_y in piece_shape:
            locked_blocks.append((
                piece_x + block_x,
                piece_y + block_y,
                piece_color
            ))

        clear_lines()

        piece_y = 0
        piece_x = 4
        piece_pixel_y = 0

        piece_index = random.randrange(len(SHAPES))
        piece_shape = SHAPES[piece_index]
        piece_color = COLORS[piece_index]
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
    for block_x, block_y, block_color in locked_blocks:
         cell_rect = pygame.Rect(
             250 + block_x * 30,
             70 + block_y * 30,
             30,
             30
         )

         pygame.draw.rect(screen, block_color, cell_rect)
         pygame.draw.rect(screen, WHITE, cell_rect, 1)

    # Заголовок
    font = pygame.font.SysFont("Arial", 60, bold=True)
    title = font.render("TETRIS", True, (255, 255, 255))
    title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 100))
    screen.blit(title, title_rect)
    score_font = pygame.font.SysFont("Arial", 28)
    score_text = score_font.render(f"Счёт: {score}", True, WHITE)
    screen.blit(score_text, (570, 180))

    

    for block_x, block_y in piece_shape:
         cell_rect = pygame.Rect(
             250 + (piece_x + block_x) * 30,
             70 + (piece_y + block_y) * 30 + int(piece_pixel_y),
             30,
             30
         )
         pygame.draw.rect(screen, piece_color, cell_rect)
         pygame.draw.rect(screen, WHITE, cell_rect, 1)

    pygame.display.flip()

# Завершение игры
pygame.quit()
sys.exit()