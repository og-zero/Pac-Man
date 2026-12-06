from ..errors import MazeGenerationError
from ..entities.direction import Direction

class Maze:
    def __init__(self, width, height, grid) -> None:
        self.width = width
        self.height = height
        self.grid = grid

    def has_wall(self, x, y, direction):

        if not (0 <= x < self.width and 0 <= y < self.height):
            return True
        
        walls = self.grid[y][x]

        return (walls & direction.wall_bit) != 0


    def can_move(self, cell, direction):
        x, y = cell

        if self.has_wall(x, y, direction):
            return False
        
        nx = x + direction.dx
        ny = y + direction.dy

        if not (0 <= nx < self.width and 0 <= ny < self.height):
            return False
        
        if self.is_blocked((nx, ny)):
            return False
        
        return True

    def neighbours(self, cell):
        walkable_neighbours = []

        for direction in Direction:
            if self.can_move(cell, direction):
                walkable_neighbours.append(
                    (cell[0] + direction.dx, cell[1] + direction.dy)
                )
                
        return walkable_neighbours


    def is_blocked(self, cell):
        x, y = cell
        return self.grid[y][x] == 15


    def corners(self):
        
        return {
            (0, 0),
            (self.width - 1, 0),
            (0, self.height - 1),
            (self.width - 1, self.height - 1),
        }

    
    def center(self):
        center_val = []

        if self.width % 2 == 0:
            center_x = [
                self.width // 2 - 1,
                self.width // 2
            ]
        else:
            center_x = [
                self.width // 2
            ]

        if self.height % 2 == 0:
            center_y = [
                self.height // 2 - 1,
                self.height // 2
            ]
        else :
            center_y = [
                self.height // 2
            ]

        for y in center_y:
            for x in center_x:
                center_val.append((x, y))

        return center_val