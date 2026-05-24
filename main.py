import numpy as np
import random

BOARD_SIZE = 8
ships = [4, 3, 2, 2, 1, 1, 1]

board = np.zeros((BOARD_SIZE, BOARD_SIZE), dtype=int)



def print_board(board):
    print("  0 1 2 3 4 5 6 7")
    for i , row in enumerate(board):
        print(i, end=' ')
        for cell in row: 
            if cell ==0:
                print('?', end=' ')
            elif cell == 1:
                print('◘',end=' ')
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
        while not placed:
            row=random.randint(0,BOARD_SIZE-1)
            col=random.randint(0,BOARD_SIZE-1)
            direction=random.choice(['up','down','right','left'])
            if is_valid_ship_placement(board, size,row, col, direction):
                place_ship(board, size,row, col, direction)
                placed=True

place_fleet(board,ships)
print_board(board)
