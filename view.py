import pygame

from model import Othello


class GameView:
    WIDTH = 940
    HEIGHT = 700
    BOARD_SIZE = 640
    CELL_SIZE = BOARD_SIZE // Othello.SIZE

    BACKGROUND = (23, 35, 45)
    BOARD_LIGHT = (71, 107, 101)
    BOARD_DARK = (64, 98, 92)
    GRID = (35, 58, 57)
    IVORY = (241, 233, 210)
    CHARCOAL = (32, 37, 43)
    AMBER = (214, 167, 93)
    RUST = (200, 117, 85)
    TEXT = (238, 239, 232)
    MUTED = (166, 181, 180)
    PANEL = (30, 46, 56)

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Corner Compass | Othello")
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 30, bold=True)
        self.heading_font = pygame.font.SysFont("arial", 19, bold=True)
        self.font = pygame.font.SysFont("arial", 16)
        self.small_font = pygame.font.SysFont("arial", 13)

    def draw_text(self, text, x, y, color=None, font=None):
        if color is None:
            color = self.TEXT
        if font is None:
            font = self.font

        image = font.render(str(text), True, color)
        self.screen.blit(image, (x, y))

    def draw(self, game, mode_name, status, last_move=None,
             nodes=0, depth=3, game_over=False):
        self.screen.fill(self.BACKGROUND)

        self.draw_text("CORNER COMPASS", 30, 20, self.TEXT, self.title_font)
        self.draw_text("OTHELLO  /  STRATEGIC AI", 32, 57, self.MUTED, self.small_font)

        board_x = 30
        board_y = 92

        legal_moves = game.get_legal_moves()
        mouse_x, mouse_y = pygame.mouse.get_pos()
        hover_row = (mouse_y - board_y) // self.CELL_SIZE
        hover_col = (mouse_x - board_x) // self.CELL_SIZE

        for row in range(Othello.SIZE):
            for col in range(Othello.SIZE):
                x = board_x + col * self.CELL_SIZE
                y = board_y + row * self.CELL_SIZE
                color = self.BOARD_LIGHT if (row + col) % 2 == 0 else self.BOARD_DARK
                pygame.draw.rect(
                    self.screen, color,
                    (x, y, self.CELL_SIZE, self.CELL_SIZE)
                )

        for i in range(Othello.SIZE + 1):
            pos_x = board_x + i * self.CELL_SIZE
            pos_y = board_y + i * self.CELL_SIZE
            pygame.draw.line(
                self.screen, self.GRID,
                (pos_x, board_y), (pos_x, board_y + self.BOARD_SIZE), 2
            )
            pygame.draw.line(
                self.screen, self.GRID,
                (board_x, pos_y), (board_x + self.BOARD_SIZE, pos_y), 2
            )

        if not game_over:
            for row, col in legal_moves:
                center = (
                    board_x + col * self.CELL_SIZE + self.CELL_SIZE // 2,
                    board_y + row * self.CELL_SIZE + self.CELL_SIZE // 2
                )
                move_color = self.RUST if (
                    row == hover_row and col == hover_col
                ) else self.AMBER
                pygame.draw.circle(self.screen, move_color, center, 6)

        for row in range(Othello.SIZE):
            for col in range(Othello.SIZE):
                piece = game.board[row][col]
                if piece == ' ':
                    continue

                center_x = board_x + col * self.CELL_SIZE + self.CELL_SIZE // 2
                center_y = board_y + row * self.CELL_SIZE + self.CELL_SIZE // 2
                radius = self.CELL_SIZE // 2 - 9

                if piece == 'B':
                    pygame.draw.circle(self.screen, (12, 16, 20), (center_x, center_y), radius)
                    pygame.draw.circle(self.screen, self.CHARCOAL, (center_x - 3, center_y - 3), radius - 4)
                else:
                    pygame.draw.circle(self.screen, (205, 198, 180), (center_x, center_y), radius)
                    pygame.draw.circle(self.screen, self.IVORY, (center_x - 3, center_y - 3), radius - 4)

        if last_move is not None:
            row, col = last_move
            center = (
                board_x + col * self.CELL_SIZE + self.CELL_SIZE // 2,
                board_y + row * self.CELL_SIZE + self.CELL_SIZE // 2
            )
            pygame.draw.circle(self.screen, self.RUST, center, 9, 2)

        panel_x = 700
        pygame.draw.rect(
            self.screen, self.PANEL,
            (panel_x, 92, 210, 510), border_radius=12
        )

        self.draw_text("MATCH", panel_x + 18, 112, self.MUTED, self.small_font)
        self.draw_text(mode_name, panel_x + 18, 136, self.TEXT, self.heading_font)

        black, white = game.get_score()
        self.draw_text("SCORE", panel_x + 18, 194, self.MUTED, self.small_font)

        pygame.draw.circle(self.screen, self.CHARCOAL, (panel_x + 28, 235), 9)
        self.draw_text("Black", panel_x + 47, 225)
        self.draw_text(black, panel_x + 155, 225, self.TEXT, self.heading_font)

        pygame.draw.circle(self.screen, self.IVORY, (panel_x + 28, 272), 9)
        self.draw_text("White", panel_x + 47, 262)
        self.draw_text(white, panel_x + 155, 262, self.TEXT, self.heading_font)

        self.draw_text("TURN", panel_x + 18, 320, self.MUTED, self.small_font)
        turn_name = "Black" if game.current_player == 'B' else "White"
        self.draw_text(turn_name, panel_x + 18, 343, self.TEXT, self.heading_font)

        self.draw_text("AI SEARCH", panel_x + 18, 397, self.MUTED, self.small_font)
        self.draw_text("Depth: " + str(depth), panel_x + 18, 423)
        self.draw_text("Nodes: " + str(nodes), panel_x + 18, 448)

        self.draw_text("STATUS", panel_x + 18, 490, self.MUTED, self.small_font)
        status_lines = [status[i:i + 23] for i in range(0, len(status), 23)]
        for i, line in enumerate(status_lines[:3]):
            self.draw_text(line, panel_x + 18, 514 + i * 20, self.TEXT, self.small_font)

        self.draw_text(
            "1 Human vs AI     2 AI vs AI     3 Two Players",
            30, 645, self.MUTED, self.small_font
        )
        self.draw_text(
            "R Restart     ESC Quit",
            30, 667, self.MUTED, self.small_font
        )

        pygame.display.flip()
