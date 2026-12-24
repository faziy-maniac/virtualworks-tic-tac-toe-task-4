"use strict";

const { EMPTY, winner, isDraw, computerMove, LINES } = window.TicTacToe;
const welcome = document.querySelector("#welcome");
const playArea = document.querySelector("#play-area");
const boardElement = document.querySelector("#board");
const statusElement = document.querySelector("#status");
const xScoreElement = document.querySelector("#x-score");
const oScoreElement = document.querySelector("#o-score");
const drawScoreElement = document.querySelector("#draw-score");
const xScoreCard = document.querySelector("#x-score-card");
const oScoreCard = document.querySelector("#o-score-card");
const xName = document.querySelector("#x-name");
const oName = document.querySelector("#o-name");

let board = Array(9).fill(EMPTY);
let mode = "computer";
let turn = "X";
let round = 1;
let ended = false;
let scores = { X: 0, O: 0, draws: 0 };
let winningLine = [];
const squares = [];

function makeBoard() {
  boardElement.replaceChildren();
  squares.length = 0;
  for (let index = 0; index < 9; index += 1) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "square";
    button.setAttribute("aria-label", `Square ${index + 1}, empty`);
    button.addEventListener("click", () => play(index));
    boardElement.append(button);
    squares.push(button);
  }
}

function render() {
  board.forEach((mark, index) => {
    const button = squares[index];
    button.textContent = mark;
    button.className = `square${mark ? ` ${mark.toLowerCase()}` : ""}${winningLine.includes(index) ? " winning" : ""}`;
    button.disabled = ended || Boolean(mark) || (mode === "computer" && turn === "O");
    button.setAttribute("aria-label", `Square ${index + 1}, ${mark || "empty"}`);
  });
  xScoreElement.textContent = String(scores.X);
  oScoreElement.textContent = String(scores.O);
  drawScoreElement.textContent = String(scores.draws);
  xScoreCard.classList.toggle("active", !ended && turn === "X");
  oScoreCard.classList.toggle("active", !ended && turn === "O");
  document.querySelector("#round-label").textContent = `ROUND ${round}`;
}

function finish(result) {
  ended = true;
  winningLine = [];
  if (result === "draw") {
    scores.draws += 1;
    statusElement.textContent = "A draw! You both played a good game.";
  } else {
    scores[result] += 1;
    for (const candidate of LINES) {
      if (candidate.every((index) => board[index] === result)) { winningLine = candidate; break; }
    }
    statusElement.textContent = mode === "computer"
      ? (result === "X" ? "You win! Great line." : "The computer wins this round.")
      : `Player ${result} wins! Nice game.`;
  }
  render();
}

function makeMove(index) {
  if (ended || board[index] !== EMPTY) return false;
  board[index] = turn;
  const result = winner(board);
  if (result) { finish(result); return false; }
  if (isDraw(board)) { finish("draw"); return false; }
  turn = turn === "X" ? "O" : "X";
  statusElement.textContent = mode === "computer" && turn === "O"
    ? "The computer is choosing…"
    : `Player ${turn}'s turn. Choose a square.`;
  render();
  return true;
}

function play(index) {
  if (ended || board[index] !== EMPTY || (mode === "computer" && turn !== "X")) return;
  if (!makeMove(index)) return;
  if (mode === "computer" && !ended) {
    const move = computerMove(board, "O");
    makeMove(move);
  }
}

function start(selectedMode) {
  mode = selectedMode;
  turn = "X";
  ended = false;
  board = Array(9).fill(EMPTY);
  winningLine = [];
  welcome.hidden = true;
  playArea.hidden = false;
  document.querySelector("#mode-label").textContent = mode === "computer" ? "VS COMPUTER" : "TWO PLAYERS";
  xName.textContent = mode === "computer" ? "YOU" : "PLAYER X";
  oName.textContent = mode === "computer" ? "COMPUTER" : "PLAYER O";
  statusElement.textContent = "Your turn. Choose a square.";
  makeBoard();
  render();
}

document.querySelector("#computer-mode").addEventListener("click", () => { round = 1; scores = { X: 0, O: 0, draws: 0 }; start("computer"); });
document.querySelector("#two-player-mode").addEventListener("click", () => { round = 1; scores = { X: 0, O: 0, draws: 0 }; start("two-player"); });
document.querySelector("#new-game").addEventListener("click", () => { round += 1; start(mode); });
