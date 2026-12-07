from pacman.backend.errors import PacmanError
from .backend.config.loader import load_config
from .backend.maze.adapter import generate_maze
from .backend.maze.debug import print_maze
from .backend.level.items import Items

def main():
    config = load_config("/home/mzougari/Desktop/Pac-Man/config.json")
    width = config.levels[0].width
    height = config.levels[0].height
    seed = config.seed
    

    maze_gen = generate_maze(width, height, seed)

    start = maze_gen.center()

    a = Items(seed=42)
    a.place_items(maze_gen, start[0], pacgum_count=50)

    print("\nStarting Pac-Man...")
    print_maze(width, height, maze_gen.grid, a.pacgums, a.super_pacgums)


if __name__ == "__main__":
    try:
        main()

    except PacmanError as e:
        print(f"Error: {e}")

    except KeyboardInterrupt:
        print("\nGame interrupted. Goodbye!")

    except Exception:
        print("An unexpected error occurred.")
        print("Please report this issue.")