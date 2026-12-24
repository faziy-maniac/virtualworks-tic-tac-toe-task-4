"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const test = require("node:test");
const game = require("./game-logic.js");
const positions = JSON.parse(fs.readFileSync("test_positions.json", "utf8"));
const toBoard = (text) => [...text].map((cell) => cell === "." ? game.EMPTY : cell);

test("all winning lines and supplied winner positions", () => {
  assert.equal(game.LINES.length, 8);
  for (const item of positions.winner) {
    assert.equal(game.winner(toBoard(item.board)), item.winner || null, item.board);
  }
});

test("all supplied draw positions", () => {
  for (const item of positions.draw) {
    assert.equal(game.isDraw(toBoard(item.board)), item.draw, item.board);
  }
});

test("computer wins first and otherwise blocks", () => {
  for (const item of positions.computer) {
    const move = game.computerMove(toBoard(item.board), item.me);
    assert.ok(item.best.includes(move), `${item.why}: selected ${move}, expected ${item.best}`);
  }
});

test("a non-forced computer move is random among free squares", () => {
  const item = positions.computer.find((candidate) => candidate.why === "any free square");
  const seen = new Set([0.01, 0.19, 0.39, 0.59, 0.79, 0.99].map((value) =>
    game.computerMove(toBoard(item.board), item.me, () => value)));
  assert.ok(seen.size > 1);
});
