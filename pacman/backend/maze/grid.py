from ..errors import MazeGenerationError
from ..entities.direction import Direction

class Maze():
    def __init__(self, width, height, grid) -> None:
        self.width = width 
        self.height = height
        self.grid = grid


    def has_wall(self, x, y, direction):

        walls = self.grid[x][y]
        return (walls & direction.wall_bit) != 0


    def can_move(self, cell, direction):
        x = cell[0]
        y = cell[1]

        if 0 > x >= len(self.grid[0]) or 0 > x >= len(self.grid):
            raise MazeGenerationError("Invalid cell coordinates.")

        return self.has_wall(x, y, direction)


    def neighbours(self, cell):
        walkable_neighbours = []

        for direction in Direction:
            if not self.can_move(cell, direction):
                x = cell[0] + direction.dx
                y = cell[1] + direction.dy

                walkable_neighbours.append((x, y))

        return walkable_neighbours


    def is_blocked(self):
        pass


    def corners(self):
        pass


    def center(self):
        pass