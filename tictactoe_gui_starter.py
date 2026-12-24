"""Optional: a window version of Tic Tac Toe with tkinter, which comes with Python.
It reuses winner(), is_draw() and computer_move() from tictactoe.py, so finish those first.

Run:  python tictactoe_gui_starter.py
"""
import tkinter as tk

import tictactoe as ttt


class App:
    def __init__(self, root):
        self.root = root
        root.title("Tic Tac Toe")
        root.resizable(False, False)
        self.board = [ttt.EMPTY] * 9
        self.over = False
        self.mode = tk.StringVar(value="computer")
        self.status = tk.Label(root, text="Your turn (X)", font=("Segoe UI", 14), padx=14, pady=10)
        self.status.grid(row=0, column=0, columnspan=3, sticky="ew")
        tk.Radiobutton(root, text="Vs computer", variable=self.mode, value="computer", command=self.reset).grid(row=1, column=0, columnspan=2, sticky="w", padx=10)
        tk.Radiobutton(root, text="Two players", variable=self.mode, value="two", command=self.reset).grid(row=1, column=2, sticky="e", padx=10)
        self.buttons = []
        for i in range(9):
            b = tk.Button(root, text="", width=3, height=1, font=("Segoe UI", 32, "bold"), command=lambda i=i: self.play(i))
            b.grid(row=2 + i // 3, column=i % 3, padx=3, pady=3)
            self.buttons.append(b)
        tk.Button(root, text="New game", command=self.reset).grid(row=5, column=0, columnspan=3, pady=10)
        self.turn = "X"

    def play(self, i):
        if self.over or self.board[i] != ttt.EMPTY or (self.mode.get() == "computer" and self.turn != "X"):
            return
        self._place(i, self.turn)
        if self._check_end():
            return
        if self.mode.get() == "computer":
            self.turn = "O"
            self.status.config(text="Computer is thinking…")
            self.root.after(250, self._computer_turn)
        else:
            self.turn = "O" if self.turn == "X" else "X"
            self.status.config(text=f"Player {self.turn}'s turn")

    def _place(self, square, mark):
        self.board[square] = mark
        self.buttons[square].config(text=mark, disabledforeground="#175c8e" if mark == "X" else "#a3482d")
        self.buttons[square].config(state="disabled")

    def _computer_turn(self):
        if self.over:
            return
        square = ttt.computer_move(self.board, "O")
        self._place(square, "O")
        if not self._check_end():
            self.turn = "X"
            self.status.config(text="Your turn (X)")

    def _check_end(self):
        result = ttt.winner(self.board)
        if result:
            self.over = True
            if self.mode.get() == "computer":
                self.status.config(text="You win!" if result == "X" else "Computer wins!")
            else:
                self.status.config(text=f"Player {result} wins!")
            return True
        if ttt.is_draw(self.board):
            self.over = True
            self.status.config(text="It's a draw!")
            return True
        return False

    def reset(self):
        self.board = [ttt.EMPTY] * 9
        self.over = False
        self.turn = "X"
        self.status.config(text="Your turn (X)")
        for button in self.buttons:
            button.config(text="", state="normal")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
