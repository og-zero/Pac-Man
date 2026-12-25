
import pygame

from mazegenerator import MazeGenerator
from .level_screen import LevelScreen


class Level1(LevelScreen):

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, level=1)

        self.background_color = (5, 5, 25)

        self.wall_color = (0, 100, 255)
        self.wall_width = 3

        # Generate the maze
        generator = MazeGenerator(
            size=(20, 20),
            perfect=False,
            entry_cell=(0, 0),
            exit_cell=(-1, -1),
            seed=42
        )

        generator.generate()

        self.maze = generator.maze

    def draw_maze(self, surface):

        rows = len(self.maze)
        cols = len(self.maze[0])

        # Available area below the header
        available_width = self.width - 40

        available_height = (
            self.height - self.header.HEIGHT - 40
        )

        # Calculate cell size to fit the maze
        cell_size = min(
            available_width // cols,
            available_height // rows
        )

        maze_width = cols * cell_size
        maze_height = rows * cell_size

        # Center the maze in the available area
        offset_x = (self.width - maze_width) // 2

        offset_y = (
            self.header.HEIGHT
            + (self.height - self.header.HEIGHT - maze_height) // 2
        )

        # Draw every cell
        for row_index, row in enumerate(self.maze):

            for col_index, cell in enumerate(row):

                x = offset_x + col_index * cell_size
                y = offset_y + row_index * cell_size

                # Top wall
                if cell & 1:
                    pygame.draw.line(
                        surface,
                        self.wall_color,
                        (x, y),
                        (x + cell_size, y),
                        self.wall_width
                    )

                # Right wall
                if cell & 2:
                    pygame.draw.line(
                        surface,
                        self.wall_color,
                        (x + cell_size, y),
                        (x + cell_size, y + cell_size),
                        self.wall_width
                    )

                # Bottom wall
                if cell & 4:
                    pygame.draw.line(
                        surface,
                        self.wall_color,
                        (x, y + cell_size),
                        (x + cell_size, y + cell_size),
                        self.wall_width
                    )

                # Left wall
                if cell & 8:
                    pygame.draw.line(
                        surface,
                        self.wall_color,
                        (x, y),
                        (x, y + cell_size),
                        self.wall_width
                    )

    def screen(self, surface):

        surface.fill(self.background_color)

        # Draw the common header
        self.draw_header(surface)

        # Draw Level 1 maze
        self.draw_maze(surface)

    def handle_event(self, event):
        pass
