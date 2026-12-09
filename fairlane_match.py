

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Fairlane Match",
    page_icon="☕",
    layout="wide"
)

st.title("☕ Fairlane Match")
st.write("Match three or more coffee shop treats to earn points!")

game_html = r"""
<!DOCTYPE html>
<html>
<head>
<style>
    body {
        font-family: Arial, sans-serif;
        background: #fffaf3;
        color: #493323;
        text-align: center;
        margin: 0;
        padding: 12px;
    }

    h2 {
        margin-bottom: 5px;
    }

    .instructions {
        margin-bottom: 18px;
        color: #705943;
    }

    .stats {
        display: flex;
        justify-content: center;
        gap: 35px;
        margin-bottom: 18px;
        font-size: 18px;
        font-weight: bold;
    }

    .stat {
        background: #f0dfca;
        padding: 12px 20px;
        border-radius: 12px;
    }

    #game-board {
        display: grid;
        grid-template-columns: repeat(8, 1fr);
        gap: 5px;
        width: min(92vw, 480px);
        margin: auto;
        background: #c5a17c;
        padding: 7px;
        border-radius: 12px;
    }

    .tile {
        aspect-ratio: 1;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #fffaf3;
        border-radius: 8px;
        font-size: clamp(20px, 5vw, 36px);
        cursor: pointer;
        user-select: none;
        transition: background 0.15s;
    }

    .tile:hover {
        background: #f7e4ce;
    }

    .tile.selected {
        background: #f6c76d;
        outline: 3px solid #87552c;
    }

    #message {
        min-height: 25px;
        margin: 15px;
        font-weight: bold;
    }

    button {
        background: #70452b;
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 9px;
        font-size: 16px;
        cursor: pointer;
        margin-top: 10px;
    }

    button:hover {
        background: #98643e;
    }
</style>
</head>

<body>

<h2>Fairlane Match</h2>
<div class="instructions">
    Select two neighboring tiles to swap them.<br>
    Match three or more identical treats!
</div>

<div class="stats">
    <div class="stat">Score: <span id="score">0</span></div>
    <div class="stat">Moves: <span id="moves">25</span></div>
</div>

<div id="game-board"></div>

<div id="message">Choose a tile to get started!</div>

<button onclick="restartGame()">New Game</button>

<script>
const SIZE = 8;
const MAX_MOVES = 25;

const treats = ["☕", "🧋", "🍩", "🧁", "🍪", "🥐"];

let board = [];
let score = 0;
let moves = MAX_MOVES;
let selected = null;
let busy = false;

const gameBoard = document.getElementById("game-board");

function randomTreat() {
    return treats[Math.floor(Math.random() * treats.length)];
}

function createBoard() {
    board = [];

    for (let row = 0; row < SIZE; row++) {
        for (let col = 0; col < SIZE; col++) {
            let item;

            do {
                item = randomTreat();
            } while (
                (col >= 2 &&
                 board[row * SIZE + col - 1] === item &&
                 board[row * SIZE + col - 2] === item) ||
                (row >= 2 &&
                 board[(row - 1) * SIZE + col] === item &&
                 board[(row - 2) * SIZE + col] === item)
            );

            board.push(item);
        }
    }
}

function renderBoard() {
    gameBoard.innerHTML = "";

    board.forEach((item, index) => {
        const tile = document.createElement("div");
        tile.className = "tile";

        if (selected === index) {
            tile.classList.add("selected");
        }

        tile.textContent = item;
        tile.dataset.index = index;

        gameBoard.appendChild(tile);
    });

    document.getElementById("score").textContent = score;
    document.getElementById("moves").textContent = moves;
}

function findMatches() {
    const matches = new Set();

    // Find horizontal matches
    for (let row = 0; row < SIZE; row++) {
        for (let col = 0; col < SIZE - 2; col++) {
            const index = row * SIZE + col;
            const item = board[index];

            if (
                item &&
                item === board[index + 1] &&
                item === board[index + 2]
            ) {
                let next = col;

                while (
                    next < SIZE &&
                    board[row * SIZE + next] === item
                ) {
                    matches.add(row * SIZE + next);
                    next++;
                }
            }
        }
    }

    // Find vertical matches
    for (let col = 0; col < SIZE; col++) {
        for (let row = 0; row < SIZE - 2; row++) {
            const index = row * SIZE + col;
            const item = board[index];

            if (
                item &&
                item === board[index + SIZE] &&
                item === board[index + 2 * SIZE]
            ) {
                let next = row;

                while (
                    next < SIZE &&
                    board[next * SIZE + col] === item
                ) {
                    matches.add(next * SIZE + col);
                    next++;
                }
            }
        }
    }

    return [...matches];
}

function dropTiles() {
    for (let col = 0; col < SIZE; col++) {
        const remaining = [];

        for (let row = SIZE - 1; row >= 0; row--) {
            const item = board[row * SIZE + col];

            if (item) {
                remaining.push(item);
            }
        }

        while (remaining.length < SIZE) {
            remaining.push(randomTreat());
        }

        for (let row = SIZE - 1; row >= 0; row--) {
            board[row * SIZE + col] =
                remaining[SIZE - 1 - row];
        }
    }
}

function resolveMatches() {
    let combo = 0;

    while (true) {
        const matches = findMatches();

        if (matches.length === 0) {
            break;
        }

        combo++;

        score += matches.length * 10 * combo;

        matches.forEach(index => {
            board[index] = null;
        });

        dropTiles();
    }

    return combo;
}

function areAdjacent(first, second) {
    const row1 = Math.floor(first / SIZE);
    const col1 = first % SIZE;

    const row2 = Math.floor(second / SIZE);
    const col2 = second % SIZE;

    return (
        (row1 === row2 && Math.abs(col1 - col2) === 1) ||
        (col1 === col2 && Math.abs(row1 - row2) === 1)
    );
}

function handleTileClick(index) {
    if (busy || moves <= 0) {
        return;
    }

    if (selected === null) {
        selected = index;
        renderBoard();
        return;
    }

    if (selected === index) {
        selected = null;
        renderBoard();
        return;
    }

    if (!areAdjacent(selected, index)) {
        selected = index;
        renderBoard();
        return;
    }

    const first = selected;
    const second = index;

    // Swap the two tiles
    [board[first], board[second]] =
        [board[second], board[first]];

    selected = null;

    const matches = findMatches();

    if (matches.length === 0) {
        // Undo swaps that do not create a match
        [board[first], board[second]] =
            [board[second], board[first]];

        document.getElementById("message").textContent =
            "No match! Try a different swap.";

        renderBoard();
        return;
    }

    moves--;

    const combos = resolveMatches();

    if (combos > 1) {
        document.getElementById("message").textContent =
            "Amazing! " + combos + " combo chain!";
    } else {
        document.getElementById("message").textContent =
            "Nice match! Keep going!";
    }

    renderBoard();

    if (moves === 0) {
        document.getElementById("message").textContent =
            "Game over! Final score: " + score;
    }
}

gameBoard.addEventListener("click", function(event) {
    const tile = event.target.closest(".tile");

    if (!tile) {
        return;
    }

    handleTileClick(Number(tile.dataset.index));
});

function restartGame() {
    score = 0;
    moves = MAX_MOVES;
    selected = null;

    createBoard();
    renderBoard();

    document.getElementById("message").textContent =
        "New game! Good luck!";
}

restartGame();
</script>

</body>
</html>
"""

components.html(game_html, height=720, scrolling=False)
