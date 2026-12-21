from .states import GameState, ALLOWED_TRANSITIONS
from .cheats import CheatState
from ..level.factory import build_level
from .scoring import Score
from ..errors import InvalidTransitionError
from .actions import Actions, MOVES_ACTIONS
from ..entities import player


MAX_DT = 0.1


class Game:
    def __init__(self, config):
        self.config = config
        self.state = GameState.MENU
        self.cheats = CheatState()
        self.score = None
        self.lives = 0
        self.level_index = 0
        self.level = None
        
    def new_game(self):
        """Start (or restart) a game from level 1."""
        self.score = Score(self.config)
        self.lives = self.config.lives
        self.level_index = 0
        self.level = build_level(self.config, self.level_index)
        self.state = GameState.PLAYING

    def update(self, dt):
        if self.state != GameState.PLAYING:
            return
        
        dt = max(0.0, min(dt, MAX_DT))
        events = self.level.update(dt, self.cheats)
        self.apply_events(events)
        self.check_end_conditions()
        
    
    def apply_events(self, events):
        for event in events:
            if event[0] == "pacgum":
                self.score.add_pacgum()
                
            elif event[0] == "super_pacgum":
                self.score.add_super()
                
            elif event[0] == "ghost_eaten":
                self.score.add_ghost(event[1])

            elif event[0] == "player_hit":
                self.lose_life()
                
    
    def lose_life(self):
        self.lives -= 1
        
        
    def check_end_conditions(self):
        if self.lives <= 0:
            self.finish_game(GameState.GAME_OVER)
            
        elif self.level.is_cleared():
            if self.level_index == len(self.config.levels) - 1:
                self.finish_game(GameState.VICTORY)
                
            else:
                self.change_state(GameState.LEVEL_COMPLETE)
                
        elif self.level.time_is_over():
            self.finish_game(GameState.GAME_OVER)
    
    
    def next_level(self):
        self.level_index += 1
        self.level = build_level(self.config, self.level_index)
        self.change_state(GameState.PLAYING)
    
        
    def handle(self, action):
        if action in MOVES_ACTIONS:
            if self.state == GameState.PLAYING:
                direction = MOVES_ACTIONS[action]
                self.level.player.set_wanted_direction(direction)

            return
            
        if action == Actions.START:
            self.new_game()
        
        if action == Actions.PAUSE:
            self.change_state(GameState.PAUSED)
            
        if action == Actions.RESUME:
            self.change_state(GameState.PLAYING)
            
        if action == Actions.MENU:
            self.change_state(GameState.MAIN_MENU)
            
        if action == Actions.NEXT:
            if self.state in (GameState.GAME_OVER, GameState.VICTORY):
                self.change_state(GameState.ENTER_NAME)
            elif self.state == GameState.LEVEL_COMPLETE:
                self.next_level()
    
    
    def snapshot(self):
        pass
    
    
    def submit_name(self, name):
        pass
    
    
    def change_state(self, new_state):
        allowed = ALLOWED_TRANSITIONS.get(self.state, set())
        
        if new_state not in allowed:
            warn(f"Refused transition {self.state.name} -> {new_state.name}")
            return False
        self.state = new_state
        return True
        
        
    def finish_game(self, end_state):
        self.change_state(end_state)