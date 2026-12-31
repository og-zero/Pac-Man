from .entity import Entity, next_cell


class Player(Entity):
    def __init__(self, start, speed):
        super().__init__(start, speed)
        self.wanted = None          # last key pressed (buffered turn)

    def set_wanted_direction(self, direction):
        self.wanted = direction

        if self.direction is not None and direction == self.direction.opposite:
            self.cell = next_cell(self.cell, self.direction)
            self.direction = direction
            self.progress = 1 - self.progress


    def respawn(self):
        self.reset_position()
        self.wanted = None

    def choose_direction(self, maze):
        if self.wanted is not None and maze.can_move(self.cell, self.wanted):
            self.direction = self.wanted
            return

        elif self.direction is not None and maze.can_move(self.cell, self.direction):
            return 

        else:
            self.direction = None