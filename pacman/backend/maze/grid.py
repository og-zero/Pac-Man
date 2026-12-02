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
        x, y = cell

        if 0 > x >= len(self.grid[0]) or 0 > x >= len(self.grid):
            raise MazeGenerationError("Invalid cell coordinates.")

        if not self.has_wall(x, y, direction):
            return True

        n_x = x + direction.dx
        n_y = y + direction.dy

        neighbour = (n_x, n_y)

        if self.is_blocked(neighbour):
            return False

        return True


    def neighbours(self, cell):
        walkable_neighbours = []

        for direction in Direction:
            if self.can_move(cell, direction):
                x = cell[0] + direction.dx
                y = cell[1] + direction.dy

                walkable_neighbours.append((x, y))

        return walkable_neighbours


    def is_blocked(self, cell):
        x, y = cell

        return self.grid[x][y] == 15


    def corners(self):
        corners_dict = {
            "Top-left": (0, 0),
            "Top-right": (self.width - 1, 0),
            "Bottom-left": (0, self.height - 1),
            "Bottom-right": (self.width - 1, self.height - 1)
        }

        corners_res = {}

        for name, cell in corners_dict.items():
            blocked = self.is_blocked(cell)
            nei = self.neighbours(cell)

            corners_res[name] = {
                "coordinate": cell,
                "blocked": blocked,
                "neighbours": nei
            }

        return corners_res

    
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