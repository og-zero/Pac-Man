from mazegenerator import MazeGenerator
from ..errors import MazeGenerationError
from pacman.backend.maze.grid import Maze


def validate_grid(width, height, grid):
    if not isinstance(grid, list):
        raise MazeGenerationError("Generated maze must be a list")

    if len(grid) != height:
        raise MazeGenerationError("Invalid maze height")

    for row in grid:
        if not isinstance(row, list):
            raise MazeGenerationError("Each maze row must be a list")

        for cell in row:
            if type(cell) is not int or not 0 <= cell <= 15:
                raise MazeGenerationError("Invalid maze cell value")


def generate_maze(width, height, seed):
    try:
        maze_gen = MazeGenerator(size=(width, height),
                      perfect=False,
                      seed=seed
                    )

        raw_grid = maze_gen.maze
        validate_grid(width, height, raw_grid)

        return Maze(width, height, raw_grid)

    except Exception as e:
        raise MazeGenerationError(
            f"Failed to generate maze: {e}"
        )