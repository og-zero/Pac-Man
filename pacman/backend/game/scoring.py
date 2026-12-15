from config.models import GameConfig

class Score(GameConfig):
    def __init__(self, config):
        self.score = 0
        self.points_per_pacgum = config.points_per_pacgum
        self.points_per_super_pacgum = config.points_per_super_pacgum
        self.points_per_ghost = config.points_per_ghost
    
    def add_pacgum(self):
        self.score += self.points_per_pacgum
        
    
    def add_super(self):
        self.score += self.points_per_super_pacgum
    
    
    def add_ghost(self, combo):
        self.score += self.points_per_ghost * 2**combo