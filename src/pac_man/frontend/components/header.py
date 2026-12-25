
import pygame


class Header:
    HEIGHT = 70

    def __init__(self, level, score=0):
        self.level = level
        self.score = score
        self.elapsed_time = 0

        self.background_color = (15, 15, 35)
        self.text_color = (255, 255, 255)

        self.font = pygame.font.SysFont(None, 32)

    def update(self, dt):
        self.elapsed_time += dt

    def format_time(self):
        total_seconds = int(self.elapsed_time)

        minutes = total_seconds // 60
        seconds = total_seconds % 60

        return f"{minutes:02}:{seconds:02}"

    def header(self, surface):
        # Draw the header background
        header_rect = pygame.Rect(
            0, 0, surface.get_width(), self.HEIGHT
        )

        pygame.draw.rect(
            surface,
            self.background_color,
            header_rect
        )

        # Prepare information
        information = [
            f"LEVEL: {self.level}",
            f"SCORE: {self.score}",
            f"TIME: {self.format_time()}"
        ]

        positions = [
            (80, self.HEIGHT // 2),
            (surface.get_width() // 2, self.HEIGHT // 2),
            (surface.get_width() - 150, self.HEIGHT // 2)
        ]

        # Draw information
        for text, position in zip(information, positions):

            text_surface = self.font.render(
                text, True, self.text_color
            )

            text_rect = text_surface.get_rect(
                center=position
            )

            surface.blit(text_surface, text_rect)
