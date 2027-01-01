from ..entities.player import Player
from ..entities.ghost import Ghost
from ..maze.grid import Maze
from ..game.collisions import check_ghosts, check_items


class Level:
    def __init__(self, maze, items, player, ghosts, level_config):
        self.maze = maze
        self.items = items
        self.player = player
        self.ghosts = ghosts
        self.config = level_config
        
        self.time_left = level_config.level_max_time
        self.frightened_timer = 0.0
        self.ghost_combo = 0
        self.events = []
    
    
    def update(self, dt):
        self.tick_timers(dt)

        # remember_player_cell = self.player.cell
        # remember_ghosts_cell = {ghost: ghost.cell for ghost in self.ghosts}

        self.player.update_movement(self.maze, dt)
        item = check_items(self.player, self.items)

        if item == "pacgum":
            self.events.append(("pacgum"))

        elif item == "super_pacgum":
            self.events.append(("super_pacgum"))
            self.on_super_pacgum()
            
        for ghost in self.ghosts:
            ghost.update(self.maze, dt)
        
        collesions = check_ghosts(self.player, self.ghosts)
        
        for result, ghost in collesions:
            if result == "eat_ghost":
                self.events.append(("ghost_eaten", self.ghost_combo))
                self.on_ghost_eaten(ghost)
                
            if result == "hit_player":
                self.events.append(("player_hit", self.ghost_combo))
                self.on_player_hit()
            
        return self.events
        
    
    def tick_timers(self, dt):
        self.time_left -= dt

        if self.frightened_timer > 0:
            self.frightened_timer -= dt
            if self.frightened_timer <= 0:
                for ghost in self.ghosts:
                    ghost.calm_down()
                self.ghost_combo = 0
        
        
    def on_super_pacgum(self):
        self.frightened_timer = 0.5

        for ghost in self.ghosts:
            ghost.set_frighten(self.config.frightened_speed_factor)
            
        self.ghosts_combo = 0
    
    
    def on_ghost_eaten(self, ghost):
        ghost.get_eaten(self.config.ghost_respawn_time)
        
        self.ghost_combo += 1
    
    
    def on_player_hit(self):
        self.player.respawn()

        for ghost in self.ghosts:
            ghost.respown()
            
        self.frightened_timer = 0.0 
        self.ghost_combo = 0
    
    
    def is_cleared(self):
        return self.items.is_level_complete()


    def time_is_over(self):
        return self.time_left <= 0