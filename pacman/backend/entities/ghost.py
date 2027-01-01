from .entity import Entity, next_cell
from enum import Enum, auto
from ..maze import pathfinding
from .direction import Direction
from .ghost_ai import FleeStrategy


class GhostMode(Enum):
    CHASE = auto()
    FRIGHTENED = auto()
    EATEN = auto()
    
     
class Ghost(Entity):
    def __init__(self, home, speed, strategy, player):
        super().__init__(home, speed)
        self.home = home
        self.mode = GhostMode.CHASE
        self.strategy = strategy
        self.player = player
        self.respawn_timer = 0.0
        self.normal_speed = speed
        self.flee_strategy = FleeStrategy
           
    
    def is_behind(self):
        if self.direction is None:
            return None

        x, y = self.cell
        return (x - self.direction.dx, y - self.direction.dy)
        
         
    def to_direction(self, from_cell, to_cell):
        for d in Direction:
            if (from_cell[0] + d.dx, from_cell[1] + d.dy) == to_cell:
                return d
            
        return None
    
    
    def choose_direction(self, maze, goal):
        if self.mode == GhostMode.FRIGHTENED:
            target = self.flee_strategy
        else:
            target = self.strategy.target(self)
            
        forbiden = self.is_behind()
        next_step = pathfinding.next_step_towards(maze, self.cell,
                                                  target, forbiden)
        
        if next_step is None:
            return None
        
        self.direction = self.to_direction(self.start, next_step)
        
        return self.direction  
    
    
    def get_eaten(self, respawn_time):
        self.mode = GhostMode.EATEN
        self.respawn_timer = respawn_time
        self.direction = None
        self.progress = 0.0
        
        
    def respawn(self):
        """Back to the home corner, chasing, at normal speed."""
        self.reset_position()  
        self.mode = GhostMode.CHASE
        self.speed = self.normal_speed
        self.respawn_timer = 0.0
    
        
    def update(self, maze, dt):
        if self.mode == GhostMode.EATEN:
            self.respawn_timer -= dt
            if self.respawn_timer <= 0:
                self.respawn()
            return                        

        self.update_movement(maze, dt) 
    
    
    def set_frighten(self, speed_factor):
        if self.mode == GhostMode.EATEN:
            return
        
        if self.mode == GhostMode.CHASE:
            self.reverse()
            
        self.mode = GhostMode.FRIGHTENED
        self.speed = self.normal_speed * speed_factor
        
    
    def reverse(self):
        if self.direction is None:
            return
 
        self.cell = next_cell(self.cell, self.direction)
        self.direction = self.direction.opposite
        self.progress = 1 - self.progress
        
    
    def calm_down(self):
        """Frightened timer ended."""
        if self.mode != GhostMode.FRIGHTENED:
            return
        self.mode = GhostMode.CHASE
        self.speed = self.normal_speed