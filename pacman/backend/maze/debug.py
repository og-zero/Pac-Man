
def print_maze(width, height, maze):
    """Print the maze as ASCII art for debugging."""

    height = len(maze)
    width = len(maze[0])

    print(f"\nMaze: {width}x{height}\n")

    for y in range(height):
        # Top wall
        print("+" + "---+" * width)

        # Cells
        row = "|"
        for x in range(width):
            cell = maze[y][x]
            symbol = "#" if cell == 15 else " "
            row += f" {symbol} |"

        print(row)

    # Bottom wall
    print("+" + "---+" * width)