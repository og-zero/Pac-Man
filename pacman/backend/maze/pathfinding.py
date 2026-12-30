from collections import deque


def _bfs(maze, start, forbidden=None):
    if isinstance(start, list):
        queue = deque(start)
        distances = {start[0]: 0} 
        parents = {start[0]: None}            
    else:
        queue = deque([start])
        distances = {start: 0} 
        parents = {start: None}

    while queue:
        current = queue.popleft()

        for neighbour in maze.neighbours(current):
            if neighbour in distances or neighbour == forbidden:
                continue

            distances[neighbour] = distances[current] + 1
            parents[neighbour] = current

            queue.append(neighbour)

    return distances, parents    


def distances_from(maze, start):
    distances, _ = _bfs(maze, start)
    return distances


def reachable_cells(maze, start):
    distances, _ = _bfs(maze, start)
    return set(distances.keys())


def first_step_towards(maze, start, goal, forbidden=None):
    _ , parents = _bfs(maze,start, forbidden)
    
    if goal not in parents:
            return None
        
    current = goal
    
    while parents[current] != start:
        current = parents[current]
    return current
    

def next_step_towards(maze, start, goal, blocked=None):

    if start == goal:
        return None
    
    step = first_step_towards(maze, start, goal, forbidden=blocked) 
    if step is None and blocked is not None:
        step = first_step_towards(maze, start, goal)
        
    return step