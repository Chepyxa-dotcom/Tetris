from settings import BOARD_WIDTH, BOARD_HEIGHT


def can_move(x, y, shape, locked_blocks):
    for block_x, block_y in shape:
        new_x = x + block_x
        new_y = y + block_y

        if new_x < 0 or new_x >= BOARD_WIDTH:
            return False

        if new_y >= BOARD_HEIGHT:
            return False

        for locked_x, locked_y, color in locked_blocks:
            if new_x == locked_x and new_y == locked_y:
                return False

    return True
def clear_lines(locked_blocks, score):
    new_blocks = []
    cleared = 0

    for y in range(BOARD_HEIGHT - 1, -1, -1):
        row = [block for block in locked_blocks if block[1] == y]

        if len(set(block[0] for block in row)) == BOARD_WIDTH:
            cleared += 1
        else:
            for x, block_y, color in row:
                new_blocks.append((x, block_y + cleared, color))

    points = [0, 100, 300, 500, 800]
    score += points[cleared]

    return new_blocks, score