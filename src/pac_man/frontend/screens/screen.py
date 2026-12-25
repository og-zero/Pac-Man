
from abc import ABC, abstractmethod


class Screen(ABC):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def update(self, dt):
        pass

    @abstractmethod
    def screen(self, surface):
        pass

    @abstractmethod
    def handle_event(self, event):
        pass
