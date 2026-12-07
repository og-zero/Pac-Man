
def print_maze(width, height, maze, pacgums, super_pacgums):
    """Print the maze as ASCII art for debugging."""
    print(maze)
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
            if cell == 15:
                symbol = "#"
            elif (x, y) in pacgums:
                symbol = "."
            elif (x, y) in super_pacgums:
                symbol = "O"
            else: 
                symbol = " "
            row += f" {symbol} |"

        print(row)

    # Bottom wall
    print("+" + "---+" * width)