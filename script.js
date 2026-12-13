'use strict';

const SIZE = 8;
const DIRECTIONS = [
  [-1, -1], [-1, 0], [-1, 1], [0, -1],
  [0, 1], [1, -1], [1, 0], [1, 1]
];
const WEIGHT_MATRIX = [
  [100, -20, 10, 5, 5, 10, -20, 100],
  [-20, -50, -2, -2, -2, -2, -50, -20],
  [10, -2, 1, 1, 1, 1, -2, 10],
  [5, -2, 1, 0, 0, 1, -2, 5],
  [5, -2, 1, 0, 0, 1, -2, 5],
  [10, -2, 1, 1, 1, 1, -2, 10],
  [-20, -50, -2, -2, -2, -2, -50, -20],
  [100, -20, 10, 5, 5, 10, -20, 100]
];

const boardElement = document.getElementById('board');
const statusElement = document.getElementById('status');
const blackScoreElement = document.getElementById('black-score');
const whiteScoreElement = document.getElementById('white-score');
const turnElement = document.getElementById('turn');
const nodesElement = document.getElementById('nodes');
const modeNameElement = document.getElementById('mode-name');
let game;
let mode = 'human-ai';
let lastMove = null;
let nodesVisited = 0;
let aiTimer = null;
let gameOver = false;
let aiThinking = false;

function newBoard() {
  const board = Array.from({ length: SIZE }, () => Array(SIZE).fill(' '));
  board[3][3] = 'W'; board[4][4] = 'W';
  board[3][4] = 'B'; board[4][3] = 'B';
  return board;
}

function newGame() {
  if (aiTimer) clearTimeout(aiTimer);
  game = { board: newBoard(), currentPlayer: 'B' };
  lastMove = null;
  nodesVisited = 0;
  gameOver = false;
  aiThinking = false;
  statusElement.textContent = 'Black moves first. Choose a legal square.';
  render();
  scheduleAI();
}

function inBounds(row, col) {
  return row >= 0 && row < SIZE && col >= 0 && col < SIZE;
}

function getFlipsInDirection(board, row, col, dr, dc, player) {
  const opponent = player === 'B' ? 'W' : 'B';
  const flips = [];
  let r = row + dr;
  let c = col + dc;
  while (inBounds(r, c)) {
    const piece = board[r][c];
    if (piece === opponent) flips.push([r, c]);
    else if (piece === player) return flips;
    else return [];
    r += dr;
    c += dc;
  }
  return [];
}

function getFlips(board, row, col, player) {
  if (!inBounds(row, col) || board[row][col] !== ' ') return [];
  const flips = [];
  for (const [dr, dc] of DIRECTIONS) {
    flips.push(...getFlipsInDirection(board, row, col, dr, dc, player));
  }
  return flips;
}

function getLegalMoves(position, player) {
  const moves = [];
  for (let row = 0; row < SIZE; row++) {
    for (let col = 0; col < SIZE; col++) {
      if (getFlips(position.board, row, col, player).length > 0) moves.push([row, col]);
    }
  }
  return moves;
}

function makeMove(position, row, col) {
  const flips = getFlips(position.board, row, col, position.currentPlayer);
  if (flips.length === 0) return false;
  position.board[row][col] = position.currentPlayer;
  for (const [r, c] of flips) position.board[r][c] = position.currentPlayer;
  position.currentPlayer = position.currentPlayer === 'B' ? 'W' : 'B';
  return true;
}

function clonePosition(position) {
  return {
    board: position.board.map(row => row.slice()),
    currentPlayer: position.currentPlayer
  };
}

function getScore(position) {
  let black = 0;
  let white = 0;
  for (const row of position.board) {
    for (const piece of row) {
      if (piece === 'B') black++;
      else if (piece === 'W') white++;
    }
  }
  return { black, white };
}

function isTerminal(position) {
  return getLegalMoves(position, 'B').length === 0 && getLegalMoves(position, 'W').length === 0;
}

function evaluate(position, aiMark) {
  const opponent = aiMark === 'B' ? 'W' : 'B';
  let positionalScore = 0;
  for (let row = 0; row < SIZE; row++) {
    for (let col = 0; col < SIZE; col++) {
      const piece = position.board[row][col];
      if (piece === aiMark) positionalScore += WEIGHT_MATRIX[row][col];
      else if (piece === opponent) positionalScore -= WEIGHT_MATRIX[row][col];
    }
  }
  const myMoves = getLegalMoves(position, aiMark).length;
  const opponentMoves = getLegalMoves(position, opponent).length;
  const mobilityScore = myMoves - opponentMoves;
  const { black, white } = getScore(position);
  const pieceDifference = aiMark === 'B' ? black - white : white - black;
  return positionalScore + 5 * mobilityScore + pieceDifference;
}

function minimax(position, depth, aiMark, alpha, beta, counter) {
  counter.count++;
  if (isTerminal(position)) {
    const { black, white } = getScore(position);
    const difference = aiMark === 'B' ? black - white : white - black;
    return difference * 1000;
  }
  if (depth <= 0) return evaluate(position, aiMark);

  const legalMoves = getLegalMoves(position, position.currentPlayer);
  if (legalMoves.length === 0) {
    const passed = clonePosition(position);
    passed.currentPlayer = passed.currentPlayer === 'B' ? 'W' : 'B';
    return minimax(passed, depth - 1, aiMark, alpha, beta, counter);
  }

  const maximizing = position.currentPlayer === aiMark;
  if (maximizing) {
    let bestScore = -Infinity;
    for (const [row, col] of legalMoves) {
      const simulated = clonePosition(position);
      makeMove(simulated, row, col);
      const score = minimax(simulated, depth - 1, aiMark, alpha, beta, counter);
      bestScore = Math.max(bestScore, score);
      alpha = Math.max(alpha, bestScore);
      if (beta <= alpha) break;
    }
    return bestScore;
  }

  let bestScore = Infinity;
  for (const [row, col] of legalMoves) {
    const simulated = clonePosition(position);
    makeMove(simulated, row, col);
    const score = minimax(simulated, depth - 1, aiMark, alpha, beta, counter);
    bestScore = Math.min(bestScore, score);
    beta = Math.min(beta, bestScore);
    if (beta <= alpha) break;
  }
  return bestScore;
}

function getAIMove(position, depth = 3) {
  const moves = getLegalMoves(position, position.currentPlayer);
  if (moves.length === 0) return null;
  const aiMark = position.currentPlayer;
  const counter = { count: 0 };
  let bestScore = -Infinity;
  let bestMove = moves[0];
  for (const [row, col] of moves) {
    const simulated = clonePosition(position);
    makeMove(simulated, row, col);
    const score = minimax(simulated, depth - 1, aiMark, -Infinity, Infinity, counter);
    if (score > bestScore) {
      bestScore = score;
      bestMove = [row, col];
    }
  }
  nodesVisited = counter.count;
  return bestMove;
}

function currentPlayerIsAI() {
  return mode === 'ai-ai' || (mode === 'human-ai' && game.currentPlayer === 'W');
}

function finishIfNeeded() {
  if (isTerminal(game)) {
    gameOver = true;
    const { black, white } = getScore(game);
    if (black > white) statusElement.textContent = `Game over. Black wins! Final score: ${black}-${white}.`;
    else if (white > black) statusElement.textContent = `Game over. White wins! Final score: ${black}-${white}.`;
    else statusElement.textContent = `Game over. It is a draw. Final score: ${black}-${white}.`;
    return true;
  }
  return false;
}

function handlePass() {
  if (gameOver) return;
  if (getLegalMoves(game, game.currentPlayer).length === 0) {
    const passedPlayer = game.currentPlayer === 'B' ? 'Black' : 'White';
    game.currentPlayer = game.currentPlayer === 'B' ? 'W' : 'B';
    statusElement.textContent = `${passedPlayer} has no legal moves. Turn passed.`;
    render();
    finishIfNeeded();
  }
}

function playMove(row, col) {
  if (gameOver || aiThinking || currentPlayerIsAI()) return;
  if (makeMove(game, row, col)) {
    lastMove = [row, col];
    statusElement.textContent = 'Move played.';
    render();
    if (!finishIfNeeded()) {
      handlePass();
      render();
      scheduleAI();
    }
  } else {
    statusElement.textContent = 'That is not a legal move.';
    render();
  }
}

function makeAIMove() {
  if (gameOver || !currentPlayerIsAI()) return;
  handlePass();
  if (gameOver || !currentPlayerIsAI()) {
    render();
    return;
  }
  const move = getAIMove(game, 3);
  if (move) {
    makeMove(game, move[0], move[1]);
    lastMove = move;
    statusElement.textContent = `AI played a move. Search nodes: ${nodesVisited}.`;
  }
  render();
  if (!finishIfNeeded()) {
    handlePass();
    render();
    scheduleAI();
  }
}

function scheduleAI() {
  if (aiTimer) clearTimeout(aiTimer);
  if (!gameOver && currentPlayerIsAI()) {
    aiThinking = true;
    aiTimer = setTimeout(() => {
      aiThinking = false;
      makeAIMove();
    }, 400);
  } else {
    aiThinking = false;
  }
}

function render() {
  const legalMoves = gameOver ? [] : getLegalMoves(game, game.currentPlayer);
  const legalSet = new Set(legalMoves.map(([r, c]) => `${r},${c}`));
  boardElement.innerHTML = '';
  for (let row = 0; row < SIZE; row++) {
    for (let col = 0; col < SIZE; col++) {
      const cell = document.createElement('button');
      cell.type = 'button';
      cell.className = 'cell';
      cell.setAttribute('role', 'gridcell');
      cell.setAttribute('aria-label', `Row ${row + 1}, column ${col + 1}${game.board[row][col] === ' ' ? ', empty' : `, ${game.board[row][col] === 'B' ? 'black' : 'white'} piece`}`);
      const key = `${row},${col}`;
      if (legalSet.has(key) && !currentPlayerIsAI() && !gameOver) cell.classList.add('legal');
      if (lastMove && lastMove[0] === row && lastMove[1] === col) cell.classList.add('last-move');
      const piece = game.board[row][col];
      if (piece !== ' ') {
        const disc = document.createElement('span');
        disc.className = `disc-piece ${piece === 'B' ? 'black' : 'white'}`;
        cell.appendChild(disc);
      }
      cell.addEventListener('click', () => playMove(row, col));
      boardElement.appendChild(cell);
    }
  }
  const { black, white } = getScore(game);
  blackScoreElement.textContent = black;
  whiteScoreElement.textContent = white;
  turnElement.textContent = game.currentPlayer === 'B' ? 'Black' : 'White';
  nodesElement.textContent = nodesVisited;
  modeNameElement.textContent = mode === 'human-ai' ? 'Human vs AI' : mode === 'ai-ai' ? 'AI vs AI' : 'Two Players';
}

document.getElementById('restart').addEventListener('click', newGame);
document.querySelectorAll('.mode-button').forEach(button => {
  button.addEventListener('click', () => {
    mode = button.dataset.mode;
    document.querySelectorAll('.mode-button').forEach(item => item.classList.toggle('active', item === button));
    newGame();
  });
});

newGame();
