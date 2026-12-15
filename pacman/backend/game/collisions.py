

def check_items(player, items):
    return items.eat(player.cell)
    
    
def check_ghosts(player, ghosts):
    result = []
    
    for ghost in ghosts:
        gx, gy = ghosts.position
        px, py = player.position
        
        if ghost.mode == "EATEN":
            continue
        
        distance = ((px - gx) ** 2 + (py - gy) ** 2) ** 0.5
        
        if distance < 0.5:
            if ghost.mode == "FRIGHTENED":
                result.append(("eat_ghost", ghost))
                
            elif ghost.mode == "CHASE":
                result.append(("hit_player", ghost))
                
        return result