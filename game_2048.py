import numpy as np
import random
import os

score = 0

def create_grid():
    temp = np.zeros((4, 4), dtype=int)
    return temp

def add_new_tile(grid):
    empty_cells = []
    for r in range(4):
        for c in range(4):
            if grid[r, c] == 0:  
                empty_cells.append((r, c))  
    if empty_cells:
        r, c = random.choice(empty_cells) 
        grid[r, c] = 2 
        
def print_grid(grid):
    print(f"Score: {score}\n")
    for row in grid:
        print("+----+----+----+----+")
        print("+",end="")
        for num in row:
            if num != 0:
                print(f"{num:^4}",end="+")
            else:
                print("    ",end="+")
        print()
    print("+----+----+----+----+")

def transpose(grid):
    rows = len(grid)
    cols = len(grid[0])
    new_grid = np.empty((cols, rows), dtype=grid.dtype)  
    
    for i in range(rows):
        for j in range(cols):
            new_grid[j][i] = grid[i][j]  
    
    return new_grid

def slide_and_merge(row):
    new_row = row[row != 0]  
    global score
    
    for i in range(len(new_row) - 1):  
        if new_row[i] == new_row[i + 1]:
            new_row[i] *= 2
            score += new_row[i]
            new_row[i + 1] = 0  
    
    new_row = new_row[new_row != 0]  
    
    final_row = np.concatenate((new_row,np.zeros(4-len(new_row), dtype=int)))
    return final_row
 
def move_left(grid):
    temp = []  
    for row in grid:  
        new_row = slide_and_merge(row)  
        temp.append(new_row)  
    return np.array(temp)

def move_right(grid):
    temp = []  
    for row in grid:  
        new_row = slide_and_merge(row[::-1])[::-1]  
        temp.append(new_row)  
    return np.array(temp) 

def move_up(grid):
    temp1 = transpose(grid)
    temp2 = move_left(temp1)
    temp1 = transpose(temp2)
    return temp1

def move_down(grid):
    temp1 = transpose(grid)
    temp2 = move_right(temp1)
    temp1 = transpose(temp2)
    return temp1

def is_game_over(grid):
    if np.any(grid == 0):  
        return False
    if np.any(grid[:, :-1] == grid[:, 1:]):  
        return False
    if np.any(grid[:-1, :] == grid[1:, :]):  
        return False
    return True  

def play_game():
    global score 
    grid = create_grid()
    add_new_tile(grid)
    add_new_tile(grid)

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')  
        
        print_grid(grid)
        print("Enter 'e' for Exit ")
        move = input("Move (W/A/S/D): ").strip().upper()

        if move == "E":
            score = 0
            os.system('cls' if os.name == 'nt' else 'clear')  
            break
        
        if move not in ("W", "A", "S", "D"):
            print("Invalid move! Use W (Up), A (Left), S (Down), D (Right).")
            input("Press 'Enter' for continue ")
            os.system('cls' if os.name == 'nt' else 'clear')  
            continue
        
        if move == "A":
            grid = move_left(grid)
        elif move == "D":
            grid = move_right(grid)
        elif move == "W":
            grid = move_up(grid)
        elif move == "S":
            grid = move_down(grid)

        if is_game_over(grid):
            print_grid(grid)
            print("Game Over! Final Score:", score)
            input("Press 'Enter' for next ")
            os.system('cls' if os.name == 'nt' else 'clear') 
            break
        
        add_new_tile(grid)

# play_game()
