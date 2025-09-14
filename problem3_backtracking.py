import random
import copy

GRID_SIZE = 9
BOX_SIZE = 3

"""Print the board"""
def print_board(board):
    print("\n     0 1 2   3 4 5   6 7 8")
    print("   ╔═══════╦═══════╦═══════╗")
    for i in range(GRID_SIZE):
        row = f" {i} ║ "
        for j in range(GRID_SIZE):
            val = board[i][j]
            row += str(val) if val != 0 else "."
            row += " "
            if (j + 1) % 3 == 0:
                row += "║ "
        print(row)
        if (i + 1) % 3 == 0 and i != 8:
            print("   ╠═══════╬═══════╬═══════╣")
    print("   ╚═══════╩═══════╩═══════╝")


"""Fill one 3x3 box with random numbers"""
def fill_box(board, row_start, col_start):
    numbers = list(range(1, 10))
    random.shuffle(numbers)
    idx = 0
    for i in range(BOX_SIZE):
        for j in range(BOX_SIZE):
            board[row_start + i][col_start + j] = numbers[idx]
            idx += 1


"""Fill all diagonal 3x3 boxes"""
def fill_diagonal_boxes(board):
    for k in range(0, GRID_SIZE, BOX_SIZE):
        fill_box(board, k, k)


"""Check if number can be placed at a cell"""
def is_valid(board, row, col, num):
    for x in range(9):
        if board[row][x] == num or board[x][col] == num:
            return False
    box_row = row - row % 3
    box_col = col - col % 3
    for i in range(BOX_SIZE):
        for j in range(BOX_SIZE):
            if board[box_row + i][box_col + j] == num:
                return False
    return True


"""Find empty cell with least possibilities"""
def find_empty_with_least_possibilities(board):
    min_options = 10
    best_cell = None
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                options = [n for n in range(1, 10) if is_valid(board, i, j, n)]
                if len(options) == 0:
                    return None
                if len(options) < min_options:
                    min_options = len(options)
                    best_cell = (i, j, options)
    return best_cell


"""Solving using backtracking"""
def solve_board(board):
    cell = find_empty_with_least_possibilities(board)
    if not cell:
        return all(all(x != 0 for x in row) for row in board)
    row, col, options = cell
    for num in options:
        board[row][col] = num
        if solve_board(board):
            return True
        board[row][col] = 0
    return False


"""Hide cells based on difficulty"""
def hide_cells(board, difficulty='easy'):
    puzzle = copy.deepcopy(board)
    hide_count = {'easy': 30, 'medium': 45, 'hard': 60}
    cells_to_hide = hide_count.get(difficulty, 30)
    hidden = 0
    while hidden < cells_to_hide:
        i = random.randint(0, 8)
        j = random.randint(0, 8)
        if puzzle[i][j] != 0:
            puzzle[i][j] = 0
            hidden += 1
    return puzzle


"""Interactive"""
def play_sudoku(puzzle, solution):
    print("\nTry solving the puzzle. Enter your moves as 'row col number'. Type 'exit' to quit.\n")
    while True:
        print_board(puzzle)
        move = input("Enter your move (e.g. 0 3 5): ")
        if move.lower() == 'exit':
            break
        try:
            r, c, n = map(int, move.strip().split())
            if puzzle[r][c] == 0:
                if solution[r][c] == n:
                    puzzle[r][c] = n
                    print("Correct.")
                    if all(all(val != 0 for val in row) for row in puzzle):
                        print("\nYou completed the puzzle successfully.")
                        break
                else:
                    print("Incorrect number.")
            else:
                print("Cell is already filled.")
        except Exception:
            print("Invalid input. Use the format: row col number")


"""fully solved"""
def generate_sudoku():
    board = [[0 for _ in range(9)] for _ in range(9)]
    fill_diagonal_boxes(board)
    if solve_board(board):
        return board
    else:
        raise RuntimeError("Failed to generate a Sudoku board")


"""Test for board generation"""
def test_generation():
    print("\nRunning Test: Sudoku Board Generation")
    board = generate_sudoku()
    assert all(all(1 <= x <= 9 for x in row) for row in board), "Board contains invalid numbers"
    print("Test Passed: Valid Sudoku board generated.")


"""Test for Solver logic"""
def test_solver():
    print("\nRunning Test: Sudoku Solver")
    board = [[0] * 9 for _ in range(9)]
    fill_diagonal_boxes(board)
    assert solve_board(board), "Solver failed to complete board"
    print("Test Passed: Solver filled the board successfully.")


"""Test for Difficulty range"""
def test_difficulty():
    print("\nRunning Test: Difficulty Levels")
    board = generate_sudoku()
    for difficulty, (min_cells, max_cells) in {
        "easy": (25, 35),
        "medium": (40, 50),
        "hard": (55, 65)
    }.items():
        puzzle = hide_cells(board, difficulty)
        count = sum(cell == 0 for row in puzzle for cell in row)
        assert min_cells <= count <= max_cells, f"{difficulty} difficulty failed with {count} hidden"
        print(f"Test Passed: {difficulty.title()} hides {count} cells.")


"""Main"""
if __name__ == "__main__":
    print("Welcome to Sudoku")

    valid_difficulties = ['easy', 'medium', 'hard']
    while True:
        difficulty = input("Select your difficulty (easy, medium, hard): ").lower().strip()
        if difficulty in valid_difficulties:
            break
        print("Invalid difficulty. Please enter 'easy', 'medium', or 'hard'.")

    full_board = generate_sudoku()
    puzzle_board = hide_cells(full_board, difficulty)

    print("\nHere is your Sudoku puzzle:")
    print_board(puzzle_board)

    play = input("\nDo you want to solve it? (y/n): ").strip().lower()
    if play == 'y':
        play_sudoku(puzzle_board, full_board)
    else:
        print("\nHere is the solved Sudoku:")
        print_board(full_board)

    print("\nTests results:")
    test_generation()
    test_solver()
    test_difficulty()

