import random

import pygame


class ObstaclePair:
    WIDTH = 80
    GAP_SIZE = 190
    EDGE_MARGIN = 80

    def __init__(self, x, window):
        self.window = window
        self.x = float(x)
        self.passed = False
        self._set_gap()

    def _set_gap(self):
        screen_height = self.window.screen.get_height() - self.window.GROUND_HEIGHT
        gap_top = random.randint(
            self.EDGE_MARGIN,
            screen_height - self.GAP_SIZE - self.EDGE_MARGIN,
        )
        self.top = pygame.Rect(round(self.x), 0, self.WIDTH, gap_top)
        bottom_y = gap_top + self.GAP_SIZE
        self.bottom = pygame.Rect(
            round(self.x),
            bottom_y,
            self.WIDTH,
            screen_height - bottom_y,
        )

    def update(self, dt):
        self.x -= 220 * dt
        self.top.x = self.bottom.x = round(self.x)

    def recycle(self, x):
        self.x = float(x)
        self.passed = False
        self._set_gap()

    def draw(self, surface):
        pygame.draw.rect(surface, (45, 180, 75), self.top)
        pygame.draw.rect(surface, (45, 180, 75), self.bottom)
