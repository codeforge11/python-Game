import asyncio

import pygame

from bird import Bird
from obstacle import ObstaclePair


class GameWindow:
    WIDTH = 800
    HEIGHT = 800
    WINDOW_SIZE = (WIDTH, HEIGHT)
    GROUND_HEIGHT = 50
    PIPE_SPACING = 300
    INITIAL_PIPE_OFFSET = 100
    FONT_SIZE = 36
    TITLE_FONT_SIZE = 56
    SCORE_TOP = 20
    GROUND_LINE_WIDTH = 8
    READY_TITLE_OFFSET = -45
    READY_HINT_OFFSET = 5
    GAME_OVER_TITLE_OFFSET = -45
    EXIT_HINT_OFFSET = 45

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(self.WINDOW_SIZE)
        pygame.display.set_caption("Flappy Pigeon")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, self.FONT_SIZE)
        self.title_font = pygame.font.Font(None, self.TITLE_FONT_SIZE)
        self.title_font.set_bold(True)
        self.bird = Bird(self)
        self.score = 0
        first_pipe_x = self.screen.get_width() + self.INITIAL_PIPE_OFFSET
        self.obstacles = [
            ObstaclePair(first_pipe_x + index * self.PIPE_SPACING, self)
            for index in range(3)
        ]
        self.state = "ready"

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if self.state == "game_over" or event.key == pygame.K_ESCAPE:
                    return False
                if event.key in (pygame.K_w, pygame.K_SPACE, pygame.K_UP):
                    self.state = "playing"
                    self.bird.flap()
        return True

    def _update(self, dt):
        if self.state != "playing":
            return

        self.bird.update(dt)
        for obstacle in self.obstacles:
            obstacle.update(dt)

            if not obstacle.passed and obstacle.top.right < self.bird.rect.left:
                obstacle.passed = True
                self.score += 1

            if obstacle.top.right < 0:
                rightmost = max(pair.top.x for pair in self.obstacles)
                obstacle.recycle(rightmost + self.PIPE_SPACING)

        if self.bird.rect.top < 0 or self.bird.rect.bottom > self.screen.get_height() - self.GROUND_HEIGHT or any(
            obstacle.top.colliderect(self.bird.rect)
            or obstacle.bottom.colliderect(self.bird.rect)
            for obstacle in self.obstacles
        ):
            self.state = "game_over"

    def _draw_text(self, text, font, y):
        surface = font.render(text, True, (255, 255, 255))
        rect = surface.get_rect(center=(self.screen.get_width() // 2, y))
        self.screen.blit(surface, rect)

    def _draw(self):
        self.screen.fill((105, 190, 240))

        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        self.bird.draw(self.screen)

        pygame.draw.rect(
            self.screen,
            (205, 170, 105),
            (
                0,
                self.screen.get_height() - self.GROUND_HEIGHT,
                self.screen.get_width(),
                self.GROUND_HEIGHT,
            ),
        )
        pygame.draw.line(
            self.screen,
            (105, 180, 75),
            (0, self.screen.get_height() - self.GROUND_HEIGHT),
            (self.screen.get_width(), self.screen.get_height() - self.GROUND_HEIGHT),
            self.GROUND_LINE_WIDTH,
        )

        score_surface = self.font.render(str(self.score), True, (255, 255, 255))
        self.screen.blit(
            score_surface,
            score_surface.get_rect(
                midtop=(self.screen.get_width() // 2, self.SCORE_TOP)
            ),
        )

        if self.state == "ready":
            center_y = self.screen.get_height() // 2
            self._draw_text(
                "Gotowy do lotu?",
                self.title_font,
                center_y + self.READY_TITLE_OFFSET,
            )
            self._draw_text(
                "Naciśnij Spację, W lub strzałkę w górę, aby podskoczyć",
                self.font,
                center_y + self.READY_HINT_OFFSET,
            )
        elif self.state == "game_over":
            center_y = self.screen.get_height() // 2
            self._draw_text(
                "Dziękujemy za grę!",
                self.title_font,
                center_y + self.GAME_OVER_TITLE_OFFSET,
            )
            self._draw_text(
                f"Twój wynik: {self.score}",
                self.font,
                center_y,
            )
            self._draw_text(
                "Naciśnij dowolny klawisz, aby zakończyć",
                self.font,
                center_y + self.EXIT_HINT_OFFSET,
            )

        pygame.display.flip()

    async def run(self):
        running = True
        while running:
            dt = min(self.clock.tick(60) / 1000, 0.05)
            running = self._handle_events()
            self._update(dt)
            self._draw()
            await asyncio.sleep(0)

        pygame.quit()


if __name__ == "__main__":
    asyncio.run(GameWindow().run())
