from ..maze.pathfinding import reachable_cells, distances_from


class ChaseStrategy:
    def target(self, ghost, maze):
        return ghost.player.cell
  
  
class AmbushStrategy:
    def target(self, ghost, maze):
        player = ghost.palyer
        px, py = player.cell
        
        if player.direction is None:
            return player.cell
        
        trget = (px + (player.direction.dx * 4),
                 py + (player.direction.dy * 4))
        
        walkable = reachable_cells(maze, ghost.cell)
        distance = min(walkable, key=lambda c: abs(c[0] - trget[0]) + abs(c[1] - trget[1]))
        
        return distance
        
        
class RandomStrategy:
    def __init__(self, rng, chase_chance=0.5):
        self.rng = rng
        self.chase_chance = chase_chance
        
    def target(self, ghost, maze):
        if self.rng.random() < self.chase_chance:
            return ghost.player.cell
        
        behind = ghost.is_behind()
        options = [n for n in maze.neighbours(ghost.cell) if n != behind]
        
        if not options:
            return ghost.player.cell
        
        return self.rng.choice(options)


class ShyStrategy:
    def target(self, ghost, maze):
        gx, gy = ghost.player.cell
        px, py = ghost.cell
        
        distance = abs(gx - px) + abs(gy - py)
        
        if distance > 8:
            return ghost.player.cell
        return ghost.home
    
    
class FleeStrategy:
    def target(self, ghost, maze):
        distances = distances_from(maze, ghost.player.cell)
        behind = ghost.is_behind()
        
        options = [n for n in maze.neighbours(ghost.cell) if n in distances]
        filtered_opt = [n for n in options if n != behind]
        
        if filtered_opt:                                      
            options = filtered_opt

        if not options:                                       
            return ghost.cell
        
        return max(sorted(options), key=lambda c: distances[c])