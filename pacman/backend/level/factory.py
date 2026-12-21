from ..errors import MazeGenerationError
from ..maze.grid import Maze
from .items import Items
from ..entities.player import Player
from ..entities.ghost import Ghost
from .level import Level
from ..entities.ghost_ai import (ChaseStrategy,
                                 AmbushStrategy,
                                 RandomStrategy,
                                 ShyStrategy)

import random 

def choose_seed(config, index):
    if index == 0:
        return config.seed
    
    return random.randrange(2**32)



def build_level(config, index):
    if index < 0 or index >= len(config.levels):
        raise IndexError(f"No level at index {index}")
    
    level_config = config.levels[index]
    seed = choose_seed(config, index)
    
    maze = Maze(config.width, config.height, seed)
    print(f"Level {index + 1} seed: {seed}")
    
    center = maze.center()
    
    items = Items(seed)
    items.place_items(maze, center, config.pacgum)
    
    player = Player(center, config.player_speed)
    
    brains = [
        ChaseStrategy(),
        AmbushStrategy(),
        RandomStrategy(),
        ShyStrategy()
    ]
    
    corners = sorted(maze.corners())
    ghosts = [
        Ghost(corner, config.ghost_speed, brain, player)
        for corner, brain in zip(corners, brains)
    ]
    
    return Level(maze, items, player, ghosts, level_config)
    
    
    
    