import pygame
from paddle import Paddle
from ball_movement import Ball
from scorecard import Scoreboard

WIDTH, HEIGHT = 900, 640
FPS = 120
PADDLE_OFFSET = 36
BG = (8, 10, 18)


def draw_center_line(screen):
    dash_h, gap = 18, 14
    x = WIDTH // 2
    y = 0
    while y < HEIGHT:
        pygame.draw.rect(screen, (40, 60, 90), (x - 2, y, 4, dash_h), border_radius=3)
        y += dash_h + gap


def draw_glow_rect(surface, rect, color, glow=12, radius=12):
    gx = pygame.Surface((rect.width + glow * 2, rect.height + glow * 2), pygame.SRCALPHA)
    for i in range(glow, 0, -1):
        a = int(22 * (i / glow))
        pygame.draw.rect(gx, (*color, a), (glow - i, glow - i, rect.width + i * 2, rect.height + i * 2), border_radius=radius + i)
    pygame.draw.rect(gx, (*color, 200), (glow, glow, rect.width, rect.height), border_radius=radius)
    surface.blit(gx, (rect.x - glow, rect.y - glow))


class InputBox:
    def __init__(self, x, y, w, h, text="", placeholder=""):
        self.rect = pygame.Rect(x, y, w, h)
        self.color = (200, 200, 220)
        self.text = text
        self.placeholder = placeholder
        self.active = False
        self.font = pygame.font.SysFont("dejavusans", 22)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                self.active = False
            else:
                if len(self.text) < 16:
                    self.text += event.unicode

    def draw(self, surface):
        draw_glow_rect(surface, self.rect, (75, 150, 240), glow=10, radius=10)
        inner = self.rect.inflate(-6, -6)
        pygame.draw.rect(surface, (12, 16, 30), inner, border_radius=8)
        txt = self.text if self.text else self.placeholder
        color = (235, 240, 250) if self.text else (140, 150, 170)
        text_surf = self.font.render(txt, True, color)
        surface.blit(text_surf, (self.rect.x + 12, self.rect.y + (self.rect.height - text_surf.get_height()) // 2))
        if self.active:
            posx = self.rect.x + 12 + text_surf.get_width() + 2
            pygame.draw.line(surface, (120, 200, 255), (posx, self.rect.y + 12), (posx, self.rect.y + self.rect.height - 12), 2)


def draw_header(surface, title):
    font = pygame.font.SysFont("orbitron", 36, bold=True)
    t = font.render(title, True, (220, 240, 255))
    surface.blit(t, (20, 18))
    # subtle subtitle
    sfont = pygame.font.SysFont("dejavusans", 14)
    subtitle = sfont.render("Futuristic PONG — best of N rounds, first to 20 each round", True, (160, 180, 200))
    surface.blit(subtitle, (20, 62))


def main():
    pygame.init()
    pygame.font.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("PONG GAME (Pygame) - Futuristic")
    clock = pygame.time.Clock()

    name1_box = InputBox(WIDTH // 2 - 260, HEIGHT // 2 - 90, 520, 54, placeholder="Player 1 (left) - enter name")
    name2_box = InputBox(WIDTH // 2 - 260, HEIGHT // 2 - 14, 520, 54, placeholder="Player 2 (right) - enter name")
    rounds_box = InputBox(WIDTH // 2 - 120, HEIGHT // 2 + 62, 240, 48, placeholder="Odd number of rounds (e.g. 3,5,7)")

    start_btn = pygame.Rect(WIDTH // 2 - 90, HEIGHT // 2 + 140, 180, 52)
    error_msg = ""
    phase = "menu"

    left_paddle = None
    right_paddle = None
    ball = None
    board = None

    player1_name = "Player 1"
    player2_name = "Player 2"

    while True:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if phase == "menu":
                name1_box.handle_event(event)
                name2_box.handle_event(event)
                rounds_box.handle_event(event)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if start_btn.collidepoint(event.pos):

                        n1 = name1_box.text.strip() or "Player 1"
                        n2 = name2_box.text.strip() or "Player 2"
                        rounds_text = rounds_box.text.strip()
                        if not rounds_text.isdigit():
                            error_msg = "Rounds must be a positive odd number (e.g. 3,5,7)."
                        else:
                            rounds = int(rounds_text)
                            if rounds <= 0 or rounds % 2 == 0:
                                error_msg = "Please enter an odd number of rounds (must be 1,3,5,...)."
                            else:

                                player1_name = n1
                                player2_name = n2
                                max_rounds = rounds

                                left_paddle = Paddle(PADDLE_OFFSET, HEIGHT // 2 - Paddle.H // 2, HEIGHT)
                                right_paddle = Paddle(WIDTH - PADDLE_OFFSET - Paddle.W, HEIGHT // 2 - Paddle.H // 2, HEIGHT)
                                ball = Ball(WIDTH // 2, HEIGHT // 2, WIDTH, HEIGHT)
                                board = Scoreboard(WIDTH, HEIGHT, player1_name, player2_name, max_rounds)
                                phase = "playing"
                                error_msg = ""

                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": start_btn.center, "button": 1}))

            elif phase == "playing":
                pass

            elif phase == "game_over":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
        if phase == "playing":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w]:
                left_paddle.move(-Paddle.SPEED * dt)
            if keys[pygame.K_s]:
                left_paddle.move(Paddle.SPEED * dt)
            if keys[pygame.K_UP]:
                right_paddle.move(-Paddle.SPEED * dt)
            if keys[pygame.K_DOWN]:
                right_paddle.move(Paddle.SPEED * dt)

            point = ball.update(dt, left_paddle.rect, right_paddle.rect)

            if point == "LEFT":
                board.point_left()
                ball.reset(direction=1)
            elif point == "RIGHT":
                board.point_right()
                ball.reset(direction=-1)

            round_winner = board.check_round_winner()
            if round_winner:
                board.register_round_win(round_winner)
                winner = board.check_game_winner()
                if winner:
                    phase = "game_over"
                else:
                    board.start_new_round()
                    ball.reset(direction=1 if round_winner == "RIGHT" else -1)

        screen.fill(BG)

        for i in range(6):
            alpha = 10 + i * 6
            bar = pygame.Surface((WIDTH, HEIGHT // 6), pygame.SRCALPHA)
            bar.fill((15 + i * 10, 24 + i * 8, 40 + i * 6, alpha))
            screen.blit(bar, (0, i * (HEIGHT // 6)))

        if phase == "menu":
            draw_header(screen, "FUTURISTIC PONG")
            box = pygame.Rect(WIDTH // 2 - 420, HEIGHT // 2 - 170, 840, 360)
            draw_glow_rect(screen, box, (80, 140, 255), glow=18, radius=18)
            inner = box.inflate(-10, -10)
            pygame.draw.rect(screen, (10, 12, 22), inner, border_radius=16)

            name1_box.draw(screen)
            name2_box.draw(screen)
            rounds_box.draw(screen)

            draw_glow_rect(screen, start_btn, (90, 220, 255), glow=14, radius=12)
            pygame.draw.rect(screen, (20, 28, 36), start_btn.inflate(-6, -6), border_radius=10)
            font = pygame.font.SysFont("orbitron", 22, bold=True)
            st = font.render("START GAME", True, (18, 24, 32))
            screen.blit(st, (start_btn.centerx - st.get_width() // 2, start_btn.centery - st.get_height() // 2))

            if error_msg:
                ef = pygame.font.SysFont("dejavusans", 16, bold=True)
                es = ef.render(error_msg, True, (255, 120, 120))
                screen.blit(es, (WIDTH // 2 - es.get_width() // 2, start_btn.top - 30))

            hint = pygame.font.SysFont("dejavusans", 13).render("Controls: W/S for left, Up/Down for right. Press Enter to start.", True, (160, 180, 200))
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, box.bottom + 12))

        elif phase in ("playing", "game_over"):
            draw_center_line(screen)
            left_paddle.draw(screen)
            right_paddle.draw(screen)
            ball.draw(screen)
            board.draw(screen)
            if phase == "game_over":
                winner = board.check_game_winner()
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((4, 8, 12, 200))
                screen.blit(overlay, (0, 0))
                font = pygame.font.SysFont("orbitron", 54, bold=True)
                if winner == "LEFT":
                    txt = f"{board.player1_name} WINS THE MATCH!"
                else:
                    txt = f"{board.player2_name} WINS THE MATCH!"
                rtext = font.render(txt, True, (220, 245, 255))
                screen.blit(rtext, (WIDTH // 2 - rtext.get_width() // 2, HEIGHT // 2 - 60))
                sf = pygame.font.SysFont("dejavusans", 20)
                instruction = sf.render("Press ESC to quit", True, (170, 190, 210))
                screen.blit(instruction, (WIDTH // 2 - instruction.get_width() // 2, HEIGHT // 2 + 10))

        pygame.display.flip()


if __name__ == "__main__":
    main()
