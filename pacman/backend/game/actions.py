from enum import Enum, auto
from ..entities.direction import Direction


class Actions(Enum):
    START = auto()
    PAUSE = auto()
    RESUME = auto()
    MENU = auto()
    NEXT = auto()
    MOVE_UP = auto()
    MOVE_DOWN = auto()
    MOVE_LEFT = auto()
    MOVE_RIGHT = auto()
    CHEAT = auto()
    
    
MOVES_ACTIONS = { 
    Actions.MOVE_UP: Direction.UP,
    Actions.MOVE_DOWN: Direction.DOWN,
    Actions.MOVE_LEFT: Direction.LEFT,
    Actions.MOVE_RIGHT: Direction.RIGHT
} 