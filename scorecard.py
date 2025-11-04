import pygame

class Scoreboard:
    TARGET_POINTS = 20

    def __init__(self, width, height, player1_name="Player 1", player2_name="Player 2", max_rounds=3):
        self.width = width
        self.height = height
        self.player1_name = player1_name
        self.player2_name = player2_name

        self.left_points = 0
        self.right_points = 0

        self.left_round_wins = 0
        self.right_round_wins = 0

        self.max_rounds = max_rounds
        self.round_number = 1

        self.font_big = pygame.font.SysFont("couriernew", 48, bold=True)
        self.font_med = pygame.font.SysFont("dejavusans", 20, bold=True)
        self.font_small = pygame.font.SysFont("dejavusans", 14)

    def point_left(self):
        self.left_points += 1

    def point_right(self):
        self.right_points += 1

    def check_round_winner(self):
        if self.left_points >= self.TARGET_POINTS:
            return "LEFT"
        if self.right_points >= self.TARGET_POINTS:
            return "RIGHT"
        return None

    def register_round_win(self, side):
        if side == "LEFT":
            self.left_round_wins += 1
        else:
            self.right_round_wins += 1

    def start_new_round(self):
        self.round_number += 1
        self.left_points = 0
        self.right_points = 0

    def check_game_winner(self):
        needed = (self.max_rounds // 2) + 1
        if self.left_round_wins >= needed:
            return "LEFT"
        if self.right_round_wins >= needed:
            return "RIGHT"
        if self.round_number > self.max_rounds:
            if self.left_round_wins > self.right_round_wins:
                return "LEFT"
            elif self.right_round_wins > self.left_round_wins:
                return "RIGHT"
            else:
                return "LEFT"
        return None

    def draw(self, surface):
        round_text = self.font_med.render(f"Round {self.round_number}/{self.max_rounds}", True, (200, 220, 255))
        surface.blit(round_text, (self.width * 0.5 - round_text.get_width() // 2, 18))

        left_name = self.font_small.render(self.player1_name, True, (230, 240, 255))
        right_name = self.font_small.render(self.player2_name, True, (230, 240, 255))
        surface.blit(left_name, (self.width * 0.5 - 300, 24))
        surface.blit(right_name, (self.width * 0.5 + 200, 24))

        lw = self.font_small.render(f"Rounds: {self.left_round_wins}", True, (160, 200, 255))
        rw = self.font_small.render(f"Rounds: {self.right_round_wins}", True, (160, 200, 255))
        surface.blit(lw, (self.width * 0.5 - 300, 46))
        surface.blit(rw, (self.width * 0.5 + 200, 46))

        lp = self.font_big.render(str(self.left_points), True, (245, 248, 255))
        rp = self.font_big.render(str(self.right_points), True, (245, 248, 255))
        surface.blit(lp, (self.width * 0.5 - 180 - lp.get_width() // 2, 96))
        surface.blit(rp, (self.width * 0.5 + 180 - rp.get_width() // 2, 96))

        llabel = self.font_small.render("SCORE", True, (160, 180, 200))
        rlabel = self.font_small.render("SCORE", True, (160, 180, 200))
        surface.blit(llabel, (self.width * 0.5 - 180 - llabel.get_width() // 2, 150))
        surface.blit(rlabel, (self.width * 0.5 + 180 - rlabel.get_width() // 2, 150))

        hint = self.font_small.render(f"First to {self.TARGET_POINTS} points wins the round", True, (150, 170, 190))
        surface.blit(hint, (self.width * 0.5 - hint.get_width() // 2, 190))

        footer = self.font_small.render(f"{self.player1_name}: {self.left_round_wins} rounds  —  {self.player2_name}: {self.right_round_wins} rounds", True, (140, 160, 180))
        surface.blit(footer, (self.width // 2 - footer.get_width() // 2, self.height - 40))
