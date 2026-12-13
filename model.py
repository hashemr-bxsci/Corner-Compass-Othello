import copy


class Othello:
    SIZE = 8
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    def __init__(self):
        self.board = [[' ' for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        self.board[3][3] = 'W'
        self.board[4][4] = 'W'
        self.board[3][4] = 'B'
        self.board[4][3] = 'B'
        self.current_player = 'B'

    def in_bounds(self, row, col):
        return 0 <= row < self.SIZE and 0 <= col < self.SIZE

    def get_flips_in_direction(self, row, col, dr, dc, player):
        opponent = 'W' if player == 'B' else 'B'
        flips = []
        r, c = row + dr, col + dc

        while self.in_bounds(r, c):
            piece = self.board[r][c]

            if piece == opponent:
                flips.append((r, c))
            elif piece == player:
                return flips
            else:
                return []

            r += dr
            c += dc

        return []

    def get_flips(self, row, col, player):
        if not self.in_bounds(row, col):
            return []
        if self.board[row][col] != ' ':
            return []

        flips = []
        for dr, dc in self.DIRECTIONS:
            flips.extend(
                self.get_flips_in_direction(row, col, dr, dc, player)
            )
        return flips

    def get_legal_moves(self, player=None):
        if player is None:
            player = self.current_player

        moves = []
        for row in range(self.SIZE):
            for col in range(self.SIZE):
                if self.get_flips(row, col, player):
                    moves.append((row, col))
        return moves

    def make_move(self, row, col):
        flips = self.get_flips(row, col, self.current_player)
        if not flips:
            return False

        self.board[row][col] = self.current_player
        for r, c in flips:
            self.board[r][c] = self.current_player

        self.current_player = 'W' if self.current_player == 'B' else 'B'
        return True

    def pass_turn(self):
        self.current_player = 'W' if self.current_player == 'B' else 'B'

    def is_terminal(self):
        return (
            len(self.get_legal_moves('B')) == 0
            and len(self.get_legal_moves('W')) == 0
        )

    def get_score(self):
        black = 0
        white = 0

        for row in self.board:
            for piece in row:
                if piece == 'B':
                    black += 1
                elif piece == 'W':
                    white += 1

        return black, white

    def check_winner(self):
        if not self.is_terminal():
            return None

        black, white = self.get_score()
        if black > white:
            return 'B'
        if white > black:
            return 'W'
        return 'Draw'

    def clone(self):
        return copy.deepcopy(self)
