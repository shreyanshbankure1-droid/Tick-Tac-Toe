grid = [[" "," "," "],
        [" "," "," "],
        [" "," "," "]]
import random
print(*grid, sep="\n")
print("---------------")
player = "O"
winner = ""
def win_check(current_move):
    for r in range(3):
        if grid[r][0] == grid[r][1] == grid[r][2] == current_move:
            return True

    for c in range(3):
        if grid[0][c] == grid[1][c] == grid[2][c] == current_move:
            return True

    if grid[0][0] == grid[1][1] == grid[2][2] == current_move:
        return True

    if grid[0][2] == grid[1][1] == grid[2][0] == current_move:
        return True

    return False

while True:
    if player == "O":
        player = "X"
        while True:
            r = int(input("Enter row: "))
            c = int(input("Enter column: "))

            if grid[r - 1][c - 1] != " ":
                print("Already occupied")
                continue
            else:
                grid[r - 1][c - 1] = player
                print(*grid, sep="\n")
                print("--------------")
                break
        if win_check(player):
            winner = player
            print(winner + " wins!!")
            break
    else:
        player = "O"
        empty = []
        for r, row in enumerate(grid):
            for c, col in enumerate(row):
                if col == " ":
                    empty.append((r, c))

        if empty:
            r, c = random.choice(empty)
            grid[r][c] = player
            print(*grid, sep="\n")
            print("--------------")
        else:
            print("No empty space left")
        if win_check(player):
            winner = player
            print(winner + " wins!!")
            break

    empty = []
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == " ":
                empty.append((r, c))

    if not empty:
        print("Its a tie")
        break











