# Tic Tac Toe

A small Tic Tac Toe game for the terminal, a browser, and an optional Tkinter window. Play against the computer or take turns with a friend. The computer checks for a winning move first, blocks an immediate loss second, and otherwise picks a free square at random.

## Play in your browser

Open [the live game](https://faziy-maniac.github.io/virtualworks-tic-tac-toe-task-4/) after GitHub Pages is enabled. To run it locally, open `index.html` in a browser or start a local server in this folder:

```sh
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Run the terminal game

Requirements: Python 3.10 or newer.

```sh
python tictactoe.py
```

Pick computer mode or two-player mode. X starts. Empty board cells show their square numbers from 0 through 8. The game checks for a win or draw after every move and asks if you want another round.

## Run the optional Tkinter game

```sh
python tictactoe_gui_starter.py
```

Tkinter is included with many Python installations. The window lets you play against the computer or switch to two players.

## Tests

The supplied Python tests exercise all winner, draw, and computer-move positions in `test_positions.json`. Additional tests cover invalid input and a complete terminal win.

```sh
python -m unittest -v
node --test test-game.cjs
```

## Sample games

For the full terminal output, see [sample-game-win.txt](sample-game-win.txt).

Here X wins in two-player mode:

```text
Player X's turn.
Choose a square (0-8): 2
 X | X | X
---+---+---
 O | O | 5
---+---+---
 6 | 7 | 8
Player X wins!
```

The final board below is a draw from the supplied test positions:

```text
 X | O | X
---+---+---
 X | O | O
---+---+---
 O | X | X
It's a draw!
```

## Example result screenshots

**Win:**

![Tic Tac Toe win example](screenshot-win.svg)

**Draw:**

![Tic Tac Toe draw example](screenshot-draw.svg)

The included `winning-lines.png` shows the eight winning lines and square numbering from the starter materials.

## What I learned

- Representing a 3 by 3 board with a list and checking all eight possible winning lines.
- Testing a computer move on a copy of the board so it cannot alter the real game.
- Keeping game rules separate from terminal and browser interfaces.
