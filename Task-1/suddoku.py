# Input board
board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

# Convert board to integers (0 = empty)
arr = [[0 if cell == "." else int(cell) for cell in row] for row in board]


def isSafe(arr, i, j, num):
    # Row check
    for col in range(9):
        if arr[i][col] == num:
            return False

    # Column check
    for row in range(9):
        if arr[row][j] == num:
            return False

    # Subgrid check
    startRow = (i // 3) * 3
    startCol = (j // 3) * 3
    for r in range(startRow, startRow + 3):
        for c in range(startCol, startCol + 3):
            if arr[r][c] == num:
                return False

    return True


def solver(arr):
    for i in range(9):
        for j in range(9):
            if arr[i][j] != 0:   # already filled
                continue

            for num in range(1, 10):
                if isSafe(arr, i, j, num):
                    arr[i][j] = num  
                    break


# Run solver
solver(arr)

# Convert back to display format
result = [[str(cell) if cell != 0 else "." for cell in row] for row in arr]


for row in result:
    print(row)
