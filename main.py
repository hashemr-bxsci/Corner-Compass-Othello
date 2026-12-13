import sys
import time
import pygame

from model import Othello
from agent import MinimaxBot, RandomBot
from view import GameView


class OthelloApp:
    def __init__(self):
        self.view = GameView()
        self.depth = 3
        self.mode = 1
        self.reset_game()

    def reset_game(self):
        self.game = Othello()
        self.last_move = None
        self.nodes = 0
        self.status = "Black moves first. Choose a legal square."
        self.last_ai_time = 0

        if self.mode == 1:
            self.players = {'B': None, 'W': MinimaxBot(self.depth)}
            self.mode_name = "Human vs AI"
        elif self.mode == 2:
            self.players = {
                'B': MinimaxBot(self.depth),
                'W': MinimaxBot(self.depth)
            }
            self.mode_name = "AI vs AI"
        else:
            self.players = {'B': None, 'W': None}
            self.mode_name = "Two Players"

    def set_mode(self, mode):
        self.mode = mode
        self.reset_game()

    def handle_pass(self):
        if self.game.is_terminal():
            return

        if not self.game.get_legal_moves():
            passed_player = self.game.current_player
            self.game.pass_turn()
            self.status = passed_player + " has no legal moves. Turn passed."

    def handle_human_move(self, position):
        x, y = position
        board_x = 30
        board_y = 92
        board_size = 640

        if not (board_x <= x < board_x + board_size):
            return
        if not (board_y <= y < board_y + board_size):
            return

        col = (x - board_x) // (board_size // 8)
        row = (y - board_y) // (board_size // 8)

        if self.game.make_move(row, col):
            self.last_move = (row, col)
            self.status = "Move played."
        else:
            self.status = "That is not a legal move."

    def make_ai_move(self):
        if self.game.is_terminal():
            return

        agent = self.players[self.game.current_player]
        if agent is None:
            return

        move = agent.get_move(self.game)
        self.nodes = getattr(agent, "nodes_visited", 0)

        if move is not None:
            self.game.make_move(*move)
            self.last_move = move
            self.status = "AI played a move. Search nodes: " + str(self.nodes)

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_1:
                        self.set_mode(1)
                    elif event.key == pygame.K_2:
                        self.set_mode(2)
                    elif event.key == pygame.K_3:
                        self.set_mode(3)

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if not self.game.is_terminal():
                        if self.players[self.game.current_player] is None:
                            self.handle_human_move(event.pos)

            self.handle_pass()

            if not self.game.is_terminal():
                active_player = self.players[self.game.current_player]

                if active_player is not None:
                    if time.time() - self.last_ai_time >= 0.4:
                        self.make_ai_move()
                        self.last_ai_time = time.time()

            if self.game.is_terminal():
                winner = self.game.check_winner()
                black, white = self.game.get_score()

                if winner == 'Draw':
                    self.status = "Game over. It is a draw."
                else:
                    self.status = winner + " wins! Final score: " + str(black) + "-" + str(white)

            self.view.draw(
                self.game,
                self.mode_name,
                self.status,
                self.last_move,
                self.nodes,
                self.depth,
                self.game.is_terminal()
            )
            self.view.clock.tick(60)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    OthelloApp().run()
