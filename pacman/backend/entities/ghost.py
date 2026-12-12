from .entity import Entity
from enum import Enum, auto
from ..maze import pathfinding
from .direction import Direction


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
        forbiden = self.is_behind()
        next_step = pathfinding.next_step_towards(maze, self.cell, 
                                                  goal, forbiden=self.is_behind())
        
        if next_step is None:
            return None
        
        self.direction = self.to_direction(self.start, next_step)
        
        return self.direction  