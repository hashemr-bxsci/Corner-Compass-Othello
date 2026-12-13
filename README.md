# Corner Compass | Othello

Corner Compass is an Othello game with a Minimax AI opponent. This repository contains **both** the browser version for GitHub Pages and the original Python/Pygame project.

## Play the browser version

1. Open `index.html` in a browser to play locally, or publish the repository with GitHub Pages.
2. Choose **Human vs AI**, **AI vs AI**, or **Two Players**.
3. Black moves first. Select a square marked with an amber dot to make a legal move.
4. Use **Restart** to begin a new game.

The browser version uses HTML, CSS, and JavaScript. Its game rules and AI are based on the included Python implementation: legal move generation in eight directions, piece flipping, a positional weight matrix, mobility, piece difference, Minimax search, and alpha-beta pruning. The search depth is 3.

## Publish with GitHub Pages

1. Create a GitHub repository and upload the contents of this folder.
2. Open the repository's **Settings**.
3. Select **Pages**.
4. Under the build/deployment section, choose **Deploy from a branch**.
5. Select the `main` branch and `/ (root)` folder, then save.
6. Wait for GitHub Pages to publish the site. The entry file is `index.html`.

Keep `index.html`, `style.css`, and `script.js` in the repository root so GitHub Pages can find them. The `original-python` folder can remain alongside them; GitHub Pages will not run the Python files, but they remain available to view and download. The website also includes a **View original Python source files** section with links to them.

## Original Python version

The `original-python` folder contains the original Pygame implementation:

- `main.py` runs the game and handles player input.
- `model.py` contains the board, legal move rules, flipping, and scoring.
- `agent.py` contains `RandomBot` and `MinimaxBot` with alpha-beta pruning.
- `view.py` draws the Pygame interface.
- `README.txt` contains the Python setup and run instructions.

To run the original desktop version, install Python 3 and Pygame, then open a terminal in `original-python` and run:

```bash
python -m pip install pygame
python main.py
```

## Controls and rules

- Black moves first.
- A legal move traps one or more opponent pieces between the new piece and another piece of the current player's color.
- Trapped pieces flip to the current player's color.
- If a player has no legal move, their turn is passed.
- The game ends when neither player has a legal move. The player with the most pieces wins.

## Project layout

```text
Corner-Compass-Othello/
├── index.html
├── style.css
├── script.js
├── README.md
└── original-python/
    ├── main.py
    ├── model.py
    ├── agent.py
    ├── view.py
    └── README.txt
```
