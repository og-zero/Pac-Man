
import pygame

from .screen import Screen
from ..components import Button


class MenuScreen(Screen):
    def __init__(self, x, y, width, height, on_play):
        super().__init__(x, y, width, height)

        self.background_color = (20, 20, 40)

        self.title_font = pygame.font.SysFont(None, 90)

        # Create the buttons
        button_width = 220
        button_height = 60

        center_x = width // 2
        
        self.on_play = on_play

        self.buttons = [
            Button(
                center_x - button_width // 2,
                height // 2,
                button_width,
                button_height,
                "PLAY",
                self.play
            ),
            Button(
                center_x - button_width // 2,
                height // 2 + 90,
                button_width,
                button_height,
                "QUIT",
                self.quit
            )
        ]

    def play(self):
        self.on_play()

    def quit(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))

    def screen(self, surface):
        surface.fill(self.background_color)

        # Draw the title
        title = self.title_font.render(
            "PAC-MAN", True, (255, 220, 0)
        )

        title_rect = title.get_rect(
            center=(self.width // 2, self.height // 3)
        )

        surface.blit(title, title_rect)

        # Draw all buttons
        for button in self.buttons:
            button.button(surface)

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)
