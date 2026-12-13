from ..maze.pathfinding import reachable_cells


class ChaseStrategy:
    def target(self, ghost, maze):
        return ghost.player.cell
  
  
class AmbushStrategy:
    def target(self, ghost, maze):
        player = ghost.player
        x, y = player.cell
        
        if player.direction is None:
            return player.cell
        
        trget = (x + (player.direction.dx * 4), y + (player.direction.dy * 4))
        
        walkbele = reachable_cells(maze, player.cell)
        return min(walkbele, key=lambda c: abs(c[0] - trget[0]) + abs(c[1] - trget[1]))
        

class RandomStrategy:
    def __init__(self, rng, chase_chance=0.5):
        self.rng = rng
        self.chase_chance = chase_chance
        
    def target(self, ghost, maze):
        if self.rng.random() <= self.chase_chance:
            return ghost.player.cell
        
        behind = self.is_behind()
        options = [n for n in maze.neighbours(ghost.player.cell) if n != behind]
        
        if not options:
            return ghost.player.cell
        
        return self.rng.choice(options)


class ShyStrategy:
    def target(self, ghost, maze):
        gx, gy = ghost.cell
        px, py = ghost.player.cell
        distance = abs(gx - px) + abs(gy - py)

        if distance > self.SHY_DISTANCE:
            return ghost.player.cell
        return ghost.home