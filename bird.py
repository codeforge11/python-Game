import pygame


class Bird:
    SIZE = 30
    START_X_RATIO = 0.2
    START_Y_RATIO = 0.45

    def __init__(self, window):
        self.rect = pygame.Rect(
            round(window.screen.get_width() * self.START_X_RATIO),
            round(window.screen.get_height() * self.START_Y_RATIO),
            self.SIZE,
            self.SIZE,
        )
        self.y = float(self.rect.y)
        self.velocity = 0.0

    def flap(self):
        self.velocity = -450

    def update(self, dt):
        self.velocity += 1400 * dt
        self.y += self.velocity * dt
        self.rect.y = round(self.y)

    def draw(self, surface):
        pygame.draw.ellipse(surface, (255, 220, 40), self.rect)
