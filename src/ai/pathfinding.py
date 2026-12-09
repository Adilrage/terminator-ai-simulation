import math

def heuristic(position, goal):
    start_column, start_row = position
    goal_column, goal_row = goal
    x = abs(goal_column - start_column)
    y = abs(goal_row - start_row)
    estimate = max(x, y)
    return estimate

def astar(environment, start, goal, other_agents=None):
    open_set = {start}
    closed_set = set()
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}
    occupied_position = []
    if other_agents is not None:
        occupied_position = [agent.position for agent in other_agents]
    while open_set:
        current = min(open_set, key=lambda position: f_score[position])
        if current == goal:
            return reconstruct_path(came_from, current)
        open_set.remove(current)
        closed_set.add(current)
        for neighbour in get_neighbours(current):
            column, row = neighbour
            if not environment.is_valid_position(column, row):
                continue
            if environment.grid[row][column] == 1:
                continue
            if neighbour in occupied_position and neighbour != goal:
                continue
            if neighbour in closed_set:
                continue
            tentative_gscore = g_score[current] + 1
            if tentative_gscore < g_score.get(neighbour, float("inf")):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_gscore
                f_score[neighbour] = tentative_gscore + heuristic(neighbour, goal)
                open_set.add(neighbour)
    return None

def get_neighbours(position):
    column, row = position
    return [
        (column - 1, row - 1),
        (column, row - 1),
        (column + 1, row - 1),
        (column - 1, row),
        (column + 1, row),
        (column - 1, row + 1),
        (column, row + 1),
        (column + 1, row + 1)
    ]

def reconstruct_path(came_from, current):
    path= [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path