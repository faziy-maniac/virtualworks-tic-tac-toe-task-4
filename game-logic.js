"use strict";

const TicTacToe = (() => {
  const EMPTY = "";
  const LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
  ];

  function winner(board) {
    for (const [a, b, c] of LINES) {
      if (board[a] && board[a] === board[b] && board[b] === board[c]) return board[a];
    }
    return null;
  }

  function freeSquares(board) {
    return board.flatMap((cell, index) => cell === EMPTY ? [index] : []);
  }

  function isDraw(board) {
    return winner(board) === null && freeSquares(board).length === 0;
  }

  function computerMove(board, me, random = Math.random) {
    const free = freeSquares(board);
    if (!free.length) throw new Error("there are no free squares");
    const other = me === "X" ? "O" : "X";
    for (const square of free) {
      const trial = board.slice();
      trial[square] = me;
      if (winner(trial) === me) return square;
    }
    for (const square of free) {
      const trial = board.slice();
      trial[square] = other;
      if (winner(trial) === other) return square;
    }
    return free[Math.floor(random() * free.length)];
  }

  return { EMPTY, LINES, winner, freeSquares, isDraw, computerMove };
})();

if (typeof module !== "undefined" && module.exports) module.exports = TicTacToe;
if (typeof window !== "undefined") window.TicTacToe = TicTacToe;
