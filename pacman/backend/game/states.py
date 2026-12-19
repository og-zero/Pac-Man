from enum import Enum, auto

class GameState(Enum):
    MAIN_MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    LEVEL_COMPLETE = auto()
    VICTORY = auto()
    GAME_OVER = auto()
    ENTER_NAME = auto()
    

ALLOWED_TRANSITIONS = dict[GameState, set[GameState]] = {
    GameState.MAIN_MENU: {GameState.PLAYING},
    GameState.PLAYING: {GameState.PAUSED, GameState.LEVEL_COMPLETE, 
                        GameState.GAME_OVER, GameState.VICTORY},
    GameState.PAUSED: {GameState.PLAYING, GameState.MAIN_MENU},
    GameState.LEVEL_COMPLETE: {GameState.PLAYING},
    GameState.VICTORY: {GameState.ENTER_NAME, GameState.MAIN_MENU},
    GameState.GAME_OVER: {GameState.ENTER_NAME, GameState.MAIN_MENU},
    GameState.ENTER_NAME: {GameState.MAIN_MENU}
}
