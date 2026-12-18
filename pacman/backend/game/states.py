from enum import Enum, auto

class GameState(Enum):
    MAIN_MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    LEVEL_COMPLETE = auto()
    VICTORY = auto()
    GAME_OVER = auto()
    ENTER_NAME = auto()
    