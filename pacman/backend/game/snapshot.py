from dataclasses import dataclass, field
from typing import Optional
from ..entities.ghost import GhostMode

FLASH_TIME = 2.0 

@dataclass(frozen=True)
class PlayerView:
    position: tuple         
    cell: tuple              
    direction: object    


@dataclass(frozen=True)
class GhostView:
    position: tuple
    direction: object        
    mode: object        
    personality: int 
    flashing: bool           

@dataclass(frozen=True)
class MazeView:
    width: int
    height: int
    walls: tuple 
        
        

@dataclass(frozen=True)
class GameSnapshot:
    state: object                           

    score: int = 0
    lives: int = 0
    level_number: int = 0                 
    level_count: int = 0
    time_left: float = 0.0

    maze: Optional[MazeView] = None
    pacgums: frozenset = frozenset()
    super_pacgums: frozenset = frozenset()
    player: Optional[PlayerView] = None
    ghosts: tuple = ()

    highscores: list = field(default_factory=list)
    qualifies: bool = False
        
        

def make_maze_view(maze):
    return MazeView(
        width=maze.width,
        height=maze.height,
        walls=tuple(tuple(row) for row in maze.grid),
    )


def make_player_view(player):
    return PlayerView(
        position=player.position,
        cell=player.cell,
        direction=player.direction,
    )


def make_ghost_view(ghost, personality, frightened_time_left):
    flashing = (ghost.mode == GhostMode.FRIGHTENED
                and frightened_time_left < FLASH_TIME)
    return GhostView(
        position=ghost.position,
        direction=ghost.direction,
        mode=ghost.mode,
        personality=personality,
        flashing=flashing,
    )