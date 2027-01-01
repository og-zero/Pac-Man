from ..entities.ghost import GhostMode

def check_items(player, items):
    return items.eat(player.cell)
    
    
def check_ghosts(player, ghosts):
    result = []
    
    for ghost in ghosts:
        gx, gy = ghost.position
        px, py = player.position
        
        if ghost.mode == "EATEN":
            continue
        
        distance = ((px - gx) ** 2 + (py - gy) ** 2) ** 0.5

        if distance < 0.5:
            if ghost.mode == GhostMode.FRIGHTENED:
                result.append(("eat_ghost", ghost))
                
            elif ghost.mode == GhostMode.CHASE:
                result.append(("hit_player", ghost))
               
        return result
    
    
def touching(player, ghost, old_player_cell, old_ghost_cell):
    player_cell = player.cell
    ghost_cell = ghost.cell
    
    if player_cell == ghost_cell:
        return True
    
    if (
        old_player_cell == ghost_cell
        and old_ghost_cell == player_cell
    ):
        return True
    
    return False