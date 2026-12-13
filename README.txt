CORNER COMPASS - OTHELLO
========================

WHAT YOU NEED
-------------
- Python 3
- Pygame

INSTALL
-------
1. Open the Corner_Compass_Othello folder in VS Code.
2. Open the terminal in that folder.
3. Run:

   python -m pip install pygame

START THE GAME
--------------
Run:

   python main.py

CONTROLS
--------
1 = Human vs AI
2 = AI vs AI
3 = Human vs Human
R = Restart the current game
ESC = Quit

HOW TO PLAY
-----------
Black moves first. Click one of the amber dots to place a piece.
A legal move must trap one or more opponent pieces between the
new piece and another piece of your color. Trapped pieces flip.

The game ends when neither player has a legal move. The player
with the most pieces wins.

PROJECT FILES
-------------
main.py   Runs the game and handles player input.
model.py  Contains the board, legal move rules, flipping, and score.
agent.py  Contains RandomBot and MinimaxBot with alpha-beta pruning.
view.py   Draws the board, pieces, legal moves, and score panel.

AI DETAILS
----------
The MinimaxBot uses:
- A positional weight matrix
- Legal move counts (mobility)
- Piece difference
- Minimax search
- Alpha-beta pruning
- copy.deepcopy to simulate possible moves

The default search depth is 3. To change it, edit:

    self.depth = 3

near the top of OthelloApp in main.py.
