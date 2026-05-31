import numpy as np
import matplotlib.pyplot as plt
import random
from termcolor import cprint

BOARD_SIZE = 8
ships = [4, 3, 2, 2, 1, 1, 1]
game_board=np.zeros((8,8))
board = np.zeros((BOARD_SIZE, BOARD_SIZE), dtype=int)

def heatGraphic(data):
    plt.figure(figsize=(6,6))
    # heatmap (белый -> красный)
    plt.imshow(data, cmap='Reds', vmin=0, vmax=1)

    plt.colorbar(label='Probability')

    # подписи в каждой клетке
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            plt.text(
                j, i,
                f"{data[i, j]:.2f}",
                ha='center',
                va='center',
                color='black'
            )

    plt.xticks(range(8))
    plt.yticks(range(8))
    plt.title("Battleship Probability Heatmap")
    plt.show()
def print_board(board):
    cprint("  0 1 2 3 4 5 6 7",'yellow')
    for i , row in enumerate(board):
        cprint(i, 'yellow',end=' ')
        for cell in row: 
            if cell ==0:
                cprint('?', end=' ')
            elif cell == 1:
                cprint('•','blue',end=' ')
            elif cell == 2:
                cprint('X','red',end=' ')
        print()
def is_valid_ship_placement(board, size,row, col, direction):

    cells = []

    if direction == 'up':
        cells = [(row - i, col) for i in range(size)]

    elif direction == 'down':
        cells = [(row + i, col) for i in range(size)]

    elif direction == 'left':
        cells = [(row, col - i) for i in range(size)]

    elif direction == 'right':
        cells = [(row, col + i) for i in range(size)]

    # 1. проверка границ + пересечения
    for r, c in cells:
        if r < 0 or r >= BOARD_SIZE:
            return False
        if c < 0 or c >= BOARD_SIZE:
            return False
        if board[r, c] != 0:
            return False

    # 2. проверка касаний
    for r, c in cells:
        r1 = max(0, r - 1)
        r2 = min(BOARD_SIZE, r + 2)
        c1 = max(0, c - 1)
        c2 = min(BOARD_SIZE, c + 2)

        area = board[r1:r2, c1:c2]

        if np.any(area == 1):
            return False

    return True
def place_ship(board, size,row, col, direction):
        if direction =='up':
            for i in range(size):
                board[row-i,col] = 1
        elif direction =='down':

            for i in range(size):
                board[row+i,col] = 1
        elif direction =='left':

            for i in range(size):
                board[row,col-i] = 1
        elif direction =='right':

            for i in range(size):
                board[row,col+i] = 1
def place_fleet(board, ships):
    for size in ships:
        placed= False
        for i in range(200):        
            row=random.randint(0,BOARD_SIZE-1)
            col=random.randint(0,BOARD_SIZE-1)
            direction=random.choice(['up','down','right','left'])
            if is_valid_ship_placement(board, size,row, col, direction):
                place_ship(board, size,row, col, direction)
                placed=True
                break
        if not placed:
            return False
def normalization(board):
    min_v = np.min(board)
    max_v = np.max(board)

    if max_v == min_v:
        return np.zeros_like(board)

    result = (board - min_v) / (max_v - min_v)
    return result
def choose_shot(prob_map, already_shot):
    best_i, best_j = -1, -1
    best_value = -1
    n, m = prob_map.shape
    for i in range(n):
        for j in range(m):
            if (i, j) in already_shot:
                continue
            if prob_map[i, j] > best_value:
                best_value = prob_map[i, j]
                best_i, best_j = i, j

    if best_i == -1:
        return None
    return best_i, best_j
def is_board_compatible(board, board_state):

    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):

            # MISS
            if board_state[i, j] == 1:
                if board[i, j] == 1:
                    return False

            # HIT
            elif board_state[i, j] == 2:
                if board[i, j] == 0:
                    return False

    return True
def map_generator(board_state):
    prob_map=np.zeros((8,8))
    for _ in range(40000):
        board=np.zeros((8,8))
        place_fleet(board,ships)
        if is_board_compatible(board,board_state):
            prob_map+=(board==1)
    return normalization(prob_map)
def is_sunk(game_board, shot, board_state):
    i, j = shot

    ship_cells = [(i, j)]

    # вверх/вниз/влево/вправо (как у тебя)
    x, y = i - 1, j
    while x >= 0 and game_board[x][y] == 1:
        ship_cells.append((x, y))
        x -= 1

    x, y = i + 1, j
    while x < 8 and game_board[x][y] == 1:
        ship_cells.append((x, y))
        x += 1

    x, y = i, j + 1
    while y < 8 and game_board[x][y] == 1:
        ship_cells.append((x, y))
        y += 1

    x, y = i, j - 1
    while y >= 0 and game_board[x][y] == 1:
        ship_cells.append((x, y))
        y -= 1

    # проверка
    for x, y in ship_cells:
        if board_state[x][y] != 2:
            return False, ship_cells

    return True, ship_cells
def detect_direction(active_hits):
    if len(active_hits) < 2:
        return None

    (x1, y1), (x2, y2) = active_hits[0], active_hits[1]

    if x1 == x2:
        return "HORIZONTAL"
    if y1 == y2:
        return "VERTICAL"

    return None
def get_ship_ends(active_hits, direction):
    xs = [x for x, y in active_hits]
    ys = [y for x, y in active_hits]

    if direction == "HORIZONTAL":
        row = xs[0]
        left = (row, min(ys) - 1)
        right = (row, max(ys) + 1)
        return [left, right]

    if direction == "VERTICAL":
        col = ys[0]
        up = (min(xs) - 1, col)
        down = (max(xs) + 1, col)
        return [up, down]

    return []
def mark_surrounding_miss(board_state, ship_cells):
    ship_set = set(ship_cells)

    for x, y in ship_cells:
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:

                nx, ny = x + dx, y + dy

                if 0 <= nx < 8 and 0 <= ny < 8:

                    # не трогаем сам корабль
                    if (nx, ny) in ship_set:
                        continue

                    # не перезаписываем попадания
                    if board_state[nx][ny] == 0:
                        board_state[nx][ny] = 1
# for i in range(1500000):
#     place_fleet(board,ships)
#     heat_map += (board == 1)
#     board=np.zeros((8,8))
# print(heat_map)


board2800k=np.array(
[[579030., 610476., 638647., 652040., 652347., 637470., 612264., 580380.],
[610025., 583178., 593953., 597463., 597789., 592504., 583852., 612734.],
[637702., 593561., 606937., 612036., 612921., 605625., 593305., 637832.],
[652927., 596860., 611991., 620372., 622141., 612035., 596799., 651623.],
[652914., 595794., 612214., 620267., 621981., 612153., 597003., 651398.],
[638469., 594912., 609650., 613131., 613013., 606639., 593468., 637992.],
[611128., 581724., 592659., 596059., 596896., 593544., 583011., 611617.],
[580600., 611009., 637643., 651081., 652540., 639097., 611354., 580131.]])
norm2800k=normalization(board2800k)

already_shot = set()
board_state = np.zeros((8,8))
prob_map=norm2800k
mode = "HUNT"
target_queue = []
target_direction = None
place_fleet(game_board,ships)
active_hits=[]

while True:

    # =========================
    # ВЫБОР ВЫСТРЕЛА
    # =========================

    if mode == "TARGET":

        # 🔥 V4 TARGET MODE
        if target_direction is None:
            candidates = []

            for x, y in active_hits:
                candidates.extend([
                    (x-1, y), (x+1, y),
                    (x, y-1), (x, y+1)
                ])
        else:
            candidates = get_ship_ends(active_hits, target_direction)

        candidates = [
            c for c in candidates
            if 0 <= c[0] < 8
            and 0 <= c[1] < 8
            and c not in already_shot
        ]

        if candidates:
            shot = candidates[0]
        else:
            mode = "HUNT"
            shot = choose_shot(prob_map, already_shot)

    else:
        shot = choose_shot(prob_map, already_shot)

    if shot is None:
        break

    i, j = shot
    print("стреляем:", shot)
    already_shot.add(shot)

    # =========================
    # HIT / MISS
    # =========================

    if game_board[i][j] == 1:
        print("!ПОПАЛ!")

        board_state[i][j] = 2
        active_hits.append((i, j))

        mode = "TARGET"
        target_direction = detect_direction(active_hits)

        # =========================
        # CHECK SUNK
        # =========================

        sunk, ship_cells = is_sunk(game_board, (i, j), board_state)

        if sunk:
            print("КОРАБЛЬ ПОТОПЛЕН!")

            for x, y in ship_cells:
                board_state[x][y] = 2

            mark_surrounding_miss(board_state, ship_cells)

            active_hits.clear()
            target_direction = None
            mode = "HUNT"

    else:
        print("мимо...")
        board_state[i][j] = 1
        prob_map = map_generator(board_state)

    # =========================
    # ОБНОВЛЕНИЕ
    # =========================

    print_board(board_state)