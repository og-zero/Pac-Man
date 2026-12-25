def next_cell(cell, direction):
    return (cell[0] + direction.dx, cell[1] + direction.dy)

class Entity:
    def __init__(self, start, speed):
        from .player import Player 
        
        self.start = start
        self.cell = start
        self.direction = None
        self.progress = 0.0
        self.speed = speed
        self.player = Player(self.start, self.speed)

    def update_movement(self, maze, dt):
        from ..game.game import Game
        game = Game()
        dt = game.update(dt)

        if self.direction is None:
            self.player.chose_direction(maze)
            if self.direction is None:
                self.progress = 0.0
                return

        self.progress += self.speed * dt

        while self.progress >= 1.0:
            self.progress -= 1.0
            self.cell = next_cell(self.cell, self.direction)
            self.player.chose_direction(maze)

            if self.direction is None:
                self.progress = 0.0
                break

    @property
    def position(self):
        x, y = self.cell

        if self.direction is None:
            return (float(x), float(y))

        n_dx = x + (self.direction.dx * self.progress)
        n_dy = y + (self.direction.dy * self.progress)

        return (n_dx, n_dy)


    def reset_position(self):
        self.cell = self.start
        self.direction  = None
        self.progress = 0.0