"""
Renju - Japanese five-in-a-row.

Two-player console game. Black (X) moves first; White (O) follows.
Standard Renju rules applied to Black:
    - A row of EXACTLY five black stones wins.
    - Overline (six or more in a row) is forbidden -> Black loses.
    - Double-four (creating two fours with a single move) is forbidden.
    - Double-three (creating two open threes with a single move) is forbidden.
White has no restrictions and wins with five OR more in a row.

Moves are entered as <column letter><row number>, e.g. "H8".
The column letter "I" is skipped (Go convention) so columns are A..H,J..P.
"""

from __future__ import annotations

SIZE = 15
EMPTY, BLACK, WHITE = ".", "X", "O"
COLS = "ABCDEFGHJKLMNOP"[:SIZE]
DIRECTIONS = [(1, 0), (0, 1), (1, 1), (1, -1)]


def make_board() -> list[list[str]]:
    return [[EMPTY] * SIZE for _ in range(SIZE)]


def in_bounds(x: int, y: int) -> bool:
    return 0 <= x < SIZE and 0 <= y < SIZE


def print_board(board: list[list[str]]) -> None:
    print()
    header = "    " + " ".join(f"{c}" for c in COLS)
    print(header)
    for y in range(SIZE):
        row_num = SIZE - y
        cells = " ".join(board[y][x] for x in range(SIZE))
        print(f"{row_num:>2}  {cells}  {row_num}")
    print(header)
    print()


def parse_move(s: str) -> tuple[int, int] | None:
    s = s.strip().upper()
    if len(s) < 2:
        return None
    col_char, row_str = s[0], s[1:]
    if col_char not in COLS or not row_str.isdigit():
        return None
    x = COLS.index(col_char)
    row = int(row_str)
    if not 1 <= row <= SIZE:
        return None
    y = SIZE - row
    return x, y


def format_move(x: int, y: int) -> str:
    return f"{COLS[x]}{SIZE - y}"


def get_line(board: list[list[str]], x: int, y: int, dx: int, dy: int, radius: int = 4) -> str:
    """Return a string of 2*radius+1 cells centered on (x,y) in direction (dx,dy).
    Off-board cells are represented as '#'.
    """
    cells = []
    for i in range(-radius, radius + 1):
        nx, ny = x + i * dx, y + i * dy
        cells.append(board[ny][nx] if in_bounds(nx, ny) else "#")
    return "".join(cells)


def runs_per_direction(board: list[list[str]], x: int, y: int, color: str) -> list[int]:
    """Lengths of the consecutive run of `color` through (x,y) for each direction."""
    runs = []
    for dx, dy in DIRECTIONS:
        run = 1
        nx, ny = x + dx, y + dy
        while in_bounds(nx, ny) and board[ny][nx] == color:
            run += 1
            nx, ny = nx + dx, ny + dy
        nx, ny = x - dx, y - dy
        while in_bounds(nx, ny) and board[ny][nx] == color:
            run += 1
            nx, ny = nx - dx, ny - dy
        runs.append(run)
    return runs


def has_four_in_dir(board: list[list[str]], x: int, y: int,
                    dx: int, dy: int, color: str) -> bool:
    """Whether placing `color` at (x,y) created a 'four' along this direction.

    A four is a 5-cell window containing 4 of `color` and 1 empty, where filling
    the empty produces exactly 5 in a row (not 6+).
    """
    line = get_line(board, x, y, dx, dy, radius=4)
    center = 4
    for start in range(0, 5):
        if not (start <= center <= start + 4):
            continue
        window = line[start:start + 5]
        if window.count(color) == 4 and window.count(EMPTY) == 1:
            empty_idx = start + window.index(EMPTY)
            test = line[:empty_idx] + color + line[empty_idx + 1:]
            run = 1
            i = empty_idx + 1
            while i < len(test) and test[i] == color:
                run += 1
                i += 1
            i = empty_idx - 1
            while i >= 0 and test[i] == color:
                run += 1
                i -= 1
            if run == 5:
                return True
    return False


def has_open_three_in_dir(board: list[list[str]], x: int, y: int,
                          dx: int, dy: int, color: str) -> bool:
    """Whether placing `color` at (x,y) created an 'open three' along this direction.

    An open three is a shape that can be extended to an open four (`_OOOO_`)
    by one additional move. Detected by simulating a single extra `color` stone
    in any empty cell of the surrounding line and looking for the open four
    pattern that includes both the original move and the extension.
    """
    line = get_line(board, x, y, dx, dy, radius=4)
    center = 4
    target = EMPTY + color * 4 + EMPTY
    for i in range(len(line)):
        if line[i] != EMPTY:
            continue
        test = line[:i] + color + line[i + 1:]
        idx = test.find(target)
        while idx != -1:
            stones_lo, stones_hi = idx + 1, idx + 4
            if stones_lo <= center <= stones_hi and stones_lo <= i <= stones_hi:
                return True
            idx = test.find(target, idx + 1)
    return False


def check_black_forbidden(board: list[list[str]], x: int, y: int) -> str | None:
    """Return a reason string if this Black move is forbidden, else None.
    Should only be called after confirming the move is not an immediate five."""
    if any(r >= 6 for r in runs_per_direction(board, x, y, BLACK)):
        return "overline (6 or more in a row)"
    fours = sum(1 for dx, dy in DIRECTIONS if has_four_in_dir(board, x, y, dx, dy, BLACK))
    if fours >= 2:
        return "double-four"
    threes = sum(1 for dx, dy in DIRECTIONS if has_open_three_in_dir(board, x, y, dx, dy, BLACK))
    if threes >= 2:
        return "double-three"
    return None


def board_full(board: list[list[str]]) -> bool:
    return all(board[y][x] != EMPTY for y in range(SIZE) for x in range(SIZE))


def main() -> None:
    board = make_board()
    print("=" * 56)
    print("  R E N J U  -  Japanese Five-in-a-Row")
    print("=" * 56)
    print("Black = X (moves first), White = O.")
    print("Enter moves like H8 (column letter + row number).")
    print("Columns: " + " ".join(COLS) + "   (note: 'I' is skipped)")
    print("Black forbidden moves: overline, double-four, double-three.")
    print('Type "quit" to exit, "pass" to skip a turn.')
    print_board(board)

    move_log: list[tuple[str, int, int]] = []
    turn = 0
    while True:
        color = BLACK if turn % 2 == 0 else WHITE
        name = "Black (X)" if color == BLACK else "White (O)"
        try:
            s = input(f"Move {turn + 1} - {name}: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return

        cmd = s.strip().lower()
        if cmd in ("quit", "exit", "q"):
            print("Goodbye.")
            return
        if cmd == "pass":
            print(f"{name} passes.")
            turn += 1
            continue
        if cmd == "undo":
            if not move_log:
                print("Nothing to undo.")
                continue
            _, ux, uy = move_log.pop()
            board[uy][ux] = EMPTY
            turn -= 1
            print_board(board)
            continue

        move = parse_move(s)
        if move is None:
            print("Invalid input. Use a format like H8 (or 'quit', 'undo', 'pass').")
            continue
        x, y = move
        if board[y][x] != EMPTY:
            print("That cell is already occupied.")
            continue

        board[y][x] = color
        runs = runs_per_direction(board, x, y, color)

        if color == BLACK:
            if any(r == 5 for r in runs):
                move_log.append((color, x, y))
                print_board(board)
                print(f"Black plays {format_move(x, y)} and wins with five in a row!")
                return
            forbidden = check_black_forbidden(board, x, y)
            if forbidden is not None:
                print_board(board)
                print(f"Black played {format_move(x, y)} - forbidden move: {forbidden}.")
                print("White wins!")
                return
        else:
            if any(r >= 5 for r in runs):
                move_log.append((color, x, y))
                print_board(board)
                print(f"White plays {format_move(x, y)} and wins with five in a row!")
                return

        move_log.append((color, x, y))
        print_board(board)

        if board_full(board):
            print("Draw - board is full.")
            return

        turn += 1


if __name__ == "__main__":
    main()
