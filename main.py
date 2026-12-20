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
locked_blocks=[]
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
                new_shape = [
                    (1, 0),
                    (1, 1),
                    (1, 2),
                    (0, 1)

                ]
                    

                if can_move(piece_x, piece_y, new_shape):
                     piece_shape = new_shape
            

    # Заливка фона
    screen.fill(BACKGROUND_COLOR)

    current_time=pygame.time.get_ticks()
    if current_time-last_fall>=500:
        if current_time - last_fall >= 500:
            if can_move(piece_x, piece_y + 1, piece_shape):
                piece_y += 1
            else:
                for block_x, block_y in piece_shape:
                    locked_blocks.append((
                        piece_x+block_x,
                        piece_y+block_y,
                        piece_color
                    ))
                piece_y=0
                piece_x=4
            last_fall=current_time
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