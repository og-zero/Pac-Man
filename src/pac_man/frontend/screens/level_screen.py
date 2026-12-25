
from .screen import Screen
from ..components import Header


class LevelScreen(Screen):
    def __init__(self, x, y, width, height, level):
        super().__init__(x, y, width, height)

        self.level = level
        self.score = 0

        # Every level gets its own header
        self.header = Header(
            level=self.level,
            score=self.score
        )

    def update(self, dt):
        self.header.update(dt)

    def draw_header(self, surface):
        self.header.header(surface)

    def handle_event(self, event):
        pass
