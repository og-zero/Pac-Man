

class Player:
    def __init__(self, start, speed):
        self.start = start          # spawn cell, used again for respawn
        self.cell = start           # cell we're coming from
        self.direction = None       # current movement, None = standing still
        self.wanted = None          # last key pressed (buffered turn)
        self.progress = 0.0         # 0.0 -> 1.0 towards the next cell
        self.speed = speed          # cells per second


    def set_wanted_direction(self, direction):
        self.wanted = direction


    def respawn(self):
        pass