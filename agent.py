import copy
import math
import random

from model import Othello


class RandomBot:
    def get_move(self, game):
        moves = game.get_legal_moves()
        if not moves:
            return None
        return random.choice(moves)


class MinimaxBot:
    WEIGHT_MATRIX = [
        [100, -20,  10,   5,   5,  10, -20, 100],
        [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
        [ 10,  -2,   1,   1,   1,   1,  -2,  10],
        [  5,  -2,   1,   0,   0,   1,  -2,   5],
        [  5,  -2,   1,   0,   0,   1,  -2,   5],
        [ 10,  -2,   1,   1,   1,   1,  -2,  10],
        [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
        [100, -20,  10,   5,   5,  10, -20, 100]
    ]

    def __init__(self, depth=3):
        self.depth = depth
        self.nodes_visited = 0

    def get_move(self, game):
        moves = game.get_legal_moves()
        if not moves:
            return None

        self.nodes_visited = 0
        ai_mark = game.current_player
        best_score = -math.inf
        best_move = moves[0]

        for move in moves:
            simulated_game = copy.deepcopy(game)
            simulated_game.make_move(*move)

            score = self.minimax(
                simulated_game,
                self.depth - 1,
                ai_mark,
                -math.inf,
                math.inf
            )

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def evaluate(self, game, ai_mark):
        opponent = 'W' if ai_mark == 'B' else 'B'
        positional_score = 0

        for row in range(Othello.SIZE):
            for col in range(Othello.SIZE):
                piece = game.board[row][col]

                if piece == ai_mark:
                    positional_score += self.WEIGHT_MATRIX[row][col]
                elif piece == opponent:
                    positional_score -= self.WEIGHT_MATRIX[row][col]

        my_moves = len(game.get_legal_moves(ai_mark))
        opponent_moves = len(game.get_legal_moves(opponent))
        mobility_score = my_moves - opponent_moves

        black, white = game.get_score()
        if ai_mark == 'B':
            piece_difference = black - white
        else:
            piece_difference = white - black

        return positional_score + 5 * mobility_score + piece_difference

    def minimax(self, game, depth, ai_mark, alpha, beta):
        self.nodes_visited += 1

        if game.is_terminal():
            black, white = game.get_score()
            difference = black - white if ai_mark == 'B' else white - black
            return difference * 1000

        if depth <= 0:
            return self.evaluate(game, ai_mark)

        legal_moves = game.get_legal_moves()

        if not legal_moves:
            simulated_game = copy.deepcopy(game)
            simulated_game.pass_turn()
            return self.minimax(
                simulated_game, depth - 1, ai_mark, alpha, beta
            )

        maximizing = game.current_player == ai_mark

        if maximizing:
            best_score = -math.inf

            for move in legal_moves:
                simulated_game = copy.deepcopy(game)
                simulated_game.make_move(*move)

                score = self.minimax(
                    simulated_game, depth - 1, ai_mark, alpha, beta
                )
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

            return best_score

        best_score = math.inf

        for move in legal_moves:
            simulated_game = copy.deepcopy(game)
            simulated_game.make_move(*move)

            score = self.minimax(
                simulated_game, depth - 1, ai_mark, alpha, beta
            )
            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score
