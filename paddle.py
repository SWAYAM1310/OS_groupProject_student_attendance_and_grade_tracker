import pygame

class Paddle:
    W, H = 14, 110
    SPEED = 540

    def __init__(self, x, y, bounds_h):
        self.rect = pygame.Rect(x, y, self.W, self.H)
        self.bounds_h = bounds_h

    def move(self, dy):
        self.rect.y += int(dy)
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > self.bounds_h:
            self.rect.bottom = self.bounds_h

    def draw(self, surface):
        pygame.draw.rect(surface, (220, 230, 245), self.rect, border_radius=10)
        pygame.draw.rect(surface, (40, 50, 70), self.rect, width=2, border_radius=10)
