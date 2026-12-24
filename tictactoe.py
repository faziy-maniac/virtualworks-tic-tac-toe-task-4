"""Play Tic Tac Toe in the terminal or import the rules for another interface."""

from __future__ import annotations

import random

EMPTY = " "
LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def print_board(board: list[str]) -> None:
    """Print a numbered 3 by 3 board; empty cells show their square number."""
    cells = [str(index) if value == EMPTY else value for index, value in enumerate(board)]
    for row in range(3):
        start = row * 3
        print(f" {cells[start]} | {cells[start + 1]} | {cells[start + 2]} ")
        if row < 2:
            print("---+---+---")


def winner(board: list[str]) -> str | None:
    """Return the winning mark, or None when neither player has a full line."""
    for a, b, c in LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board: list[str]) -> bool:
    """Return True when all squares are full and neither player has won."""
    return winner(board) is None and not free_squares(board)


def free_squares(board: list[str]) -> list[int]:
    return [index for index, cell in enumerate(board) if cell == EMPTY]


def computer_move(board: list[str], me: str) -> int:
    """Win if possible, otherwise block, otherwise choose a random free square."""
    if me not in ("X", "O"):
        raise ValueError("me must be 'X' or 'O'")
    free = free_squares(board)
    if not free:
        raise ValueError("there are no free squares")

    other = "O" if me == "X" else "X"
    for square in free:
        trial = board.copy()
        trial[square] = me
        if winner(trial) == me:
            return square
    for square in free:
        trial = board.copy()
        trial[square] = other
        if winner(trial) == other:
            return square
    return random.choice(free)


def ask_square(board: list[str]) -> int:
    """Prompt until the player enters an available square from 0 through 8."""
    while True:
        try:
            raw = input("Choose a square (0-8): ").strip()
        except EOFError:
            raise
        try:
            square = int(raw)
        except ValueError:
            print("Enter a whole number from 0 to 8.")
            continue
        if square not in range(9):
            print("That square is outside the board. Choose 0 through 8.")
        elif board[square] != EMPTY:
            print("That square is already taken. Choose an empty one.")
        else:
            return square


def choose_mode() -> str:
    while True:
        print("\n1. Play against the computer\n2. Two players")
        choice = input("Choose a mode (1 or 2): ").strip()
        if choice in ("1", "2"):
            return choice
        print("Enter 1 or 2.")


def play_game(mode: str) -> str:
    """Run one game and return 'X', 'O', or 'draw'."""
    board = [EMPTY] * 9
    turn = "X"
    print("\nSquare numbers go from 0 to 8. X starts.")
    print_board(board)

    while True:
        if mode == "1" and turn == "O":
            square = computer_move(board, "O")
            print(f"Computer chooses square {square}.")
        else:
            print(f"\nPlayer {turn}'s turn.")
            square = ask_square(board)
        board[square] = turn
        print_board(board)

        result = winner(board)
        if result:
            print(f"Player {result} wins!")
            return result
        if is_draw(board):
            print("It's a draw!")
            return "draw"
        turn = "O" if turn == "X" else "X"


def main() -> None:
    print("=== Tic Tac Toe ===")
    try:
        while True:
            result = play_game(choose_mode())
            again = input("Play again? (y/n): ").strip().lower()
            if again not in ("y", "yes"):
                print("Thanks for playing!")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended. Thanks for playing!")


if __name__ == "__main__":
    main()
