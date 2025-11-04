import pygame
import random
from collections import deque

class Ball:
    R = 10
    BASE_SPEED = 420            # px/s
    SPEED_GROWTH = 1.06         # per paddle hit
    MAX_SPEED = 1100

    def __init__(self, x, y, bounds_w, bounds_h):
        self.bounds_w = bounds_w
        self.bounds_h = bounds_h
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(self.BASE_SPEED, self.BASE_SPEED).rotate(random.randrange(-35, 35))
        self.trail = deque(maxlen=14)

    def reset(self, direction=None):
        self.pos.update(self.bounds_w / 2, self.bounds_h / 2)
        angle = random.uniform(-28, 28)
        speed = self.BASE_SPEED
        dir_x = 1 if direction is None else (1 if direction > 0 else -1)
        self.vel = pygame.Vector2(speed * dir_x, 0).rotate(angle)
        self.trail.clear()

    def _wall_bounce(self):
        if self.pos.y - self.R <= 0 and self.vel.y < 0:
            self.vel.y *= -1
            self.pos.y = self.R + 1
        if self.pos.y + self.R >= self.bounds_h and self.vel.y > 0:
            self.vel.y *= -1
            self.pos.y = self.bounds_h - self.R - 1

    def _paddle_bounce(self, paddle_rect):
        ball_rect = pygame.Rect(int(self.pos.x - self.R), int(self.pos.y - self.R), self.R*2, self.R*2)
        if ball_rect.colliderect(paddle_rect):
            if self.vel.x > 0:
                self.pos.x = paddle_rect.left - self.R - 1
            else:
                self.pos.x = paddle_rect.right + self.R + 1

            offset = (self.pos.y - paddle_rect.centery) / (paddle_rect.height / 2)
            offset = max(-1, min(1, offset))
            angle = offset * 45  # max ±45°
            speed = min(max(self.vel.length() * self.SPEED_GROWTH, self.BASE_SPEED * 0.9), self.MAX_SPEED)
            direction = -1 if self.vel.x > 0 else 1
            self.vel = pygame.Vector2(speed * direction, 0).rotate(angle)

    def update(self, dt, left_paddle_rect, right_paddle_rect):
        self.trail.appendleft((int(self.pos.x), int(self.pos.y)))
        self.pos += self.vel * dt

        self._wall_bounce()

        if self.vel.x < 0:
            self._paddle_bounce(left_paddle_rect)
        else:
            self._paddle_bounce(right_paddle_rect)

        if self.pos.x < -self.R:
            return "RIGHT"
        if self.pos.x > self.bounds_w + self.R:
            return "LEFT"
        return None

    def draw(self, surface):
        for i, (tx, ty) in enumerate(list(self.trail)[:10][::-1]):
            alpha = max(18, 230 - i * 26)
            radius = max(2, self.R - i // 2)
            glow = pygame.Surface((radius*4, radius*4), pygame.SRCALPHA)
            pygame.draw.circle(glow, (120, 200, 255, alpha), (radius*2, radius*2), radius)
            surface.blit(glow, (tx - radius*2, ty - radius*2), special_flags=pygame.BLEND_PREMULTIPLIED)

        pygame.draw.circle(surface, (245, 245, 255), (int(self.pos.x), int(self.pos.y)), self.R)
        pygame.draw.circle(surface, (50, 60, 80), (int(self.pos.x), int(self.pos.y)), self.R, width=2)
