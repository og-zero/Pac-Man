
import pygame


class Button:
    def __init__(self, x, y, width, height, text, link=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.link = link

        self.color = (0, 0, 255)
        self.hover_color = (30, 80, 255)
        self.text_color = (255, 255, 255)

        self.font = pygame.font.SysFont(None, 36)

    def button(self, surface):
        # Detect whether the mouse is over the button
        mouse_position = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_position) else self.color

        # Draw the button rectangle
        pygame.draw.rect(surface, color, self.rect, border_radius=8)

        # Render the button text
        text_surface = self.font.render(
            self.text, True, self.text_color
        )

        text_rect = text_surface.get_rect(
            center=self.rect.center
        )

        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                if self.link:
                    self.link()
