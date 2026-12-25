from ..maze.pathfinding import reachable_cells
from ..errors import ConfigError
import random

PACGUM = "pacgum"
SUPER_PACGUM = "super_pacgum"

class Items:
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.pacgums = set()
        self.super_pacgums = set()

    def place_items(self, maze, start, pacgum_count):
        corners = set(maze.corners())
        walkable_cells = reachable_cells(maze, start)
        player_start = maze.center()

        candidates = walkable_cells - corners - {*player_start}

        actual_count = max(0, min(pacgum_count, len(candidates)))

        pacgums = self.rng.sample(
            sorted(candidates),
            actual_count
        )

        self.super_pacgums = corners & walkable_cells
        if len(self.super_pacgums) < len(corners):
            raise ConfigError("Warning: some corners are unreachable, "
              "skipping their super-pacgums")

        self.pacgums = set(pacgums)


    def eat(self, cell):
        if cell in self.pacgums:
            self.pacgums.remove(cell)
            return PACGUM

        if cell in self.super_pacgums:
            self.super_pacgums.remove(cell)
            return SUPER_PACGUM

        return None


    def is_level_complete(self):
        return not self.pacgums and not self.super_pacgums
