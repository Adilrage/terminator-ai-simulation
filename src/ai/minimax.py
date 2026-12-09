from ai.distance import calculate_distacnce
from ai.pathfinding import get_neighbours

def valid_moves(position, environment, occupied_position):
    valid_moves =[]
    for move in get_neighbours(position):
        column, row = move
        if not environment.is_valid_position(column,row):
            continue
        if environment.grid[row][column] == 1:
            continue
        if move in occupied_position:
            continue
        valid_moves.append(move)
    return valid_moves

def evaluate_state(t1000_position, john_position, environment):
    if john_position in environment.safe_zone:
        return -1000
    distance = calculate_distacnce(t1000_position, john_position)
    return -distance

def minimax(t1000_position, john_position,depth, is_maximising,environment, other_position):
    if depth == 0 or john_position in environment.safe_zone:
        return evaluate_state(t1000_position, john_position, environment)
    if is_maximising:
        best_score = float("-inf")
        moves = valid_moves(t1000_position, environment, [john_position] + other_position)
        if not moves:
            return evaluate_state(t1000_position, john_position, environment)
        for move in moves:
            score = minimax(move, john_position, depth -1, False, environment, other_position)
            best_score = max(best_score, score)
        return best_score
    else:
        best_score = float("inf")
        moves = valid_moves(john_position, environment, [john_position] + other_position)
        if not moves:
            return evaluate_state(t1000_position, john_position, environment)
        for move in moves:
            score = minimax(t1000_position, move, depth  -1, True, environment, other_position)
            best_score = min(best_score, score)
        return best_score

def choosing_minimax(t1000_position, john_position, environment, other_agents, depth=2):
    other_position = [
        agent.position for agent in other_agents
        if agent.name != "john conner" and agent.is_alive()
    ]
    moves = valid_moves(t1000_position, environment, [john_position] + other_position)
    best_move = None
    best_score = float("-inf")
    for move in moves:
        score = minimax(move, john_position, depth -1, False, environment, other_position)
        if score > best_score:
            best_score = score
            best_move = move
    print(f"T-1000 minimax selected: {best_move} | score: {best_score}")
    return best_move


def john_evaluate_state(john_position, t1000_position, environment):
    if john_position in environment.safe_zone:
        return 1000
    distance = calculate_distacnce(john_position, t1000_position)
    distance_to_safety = min(
        calculate_distacnce(john_position, zone)
        for zone in environment.safe_zone
        )
    score = distance - distance_to_safety
    return score

def john_minimax(john_position, t1000_position, depth, is_maximising, environment, other_position):
    if depth == 0 or john_position in environment.safe_zone:
        return john_evaluate_state(john_position, t1000_position, environment)
    if is_maximising:
        best_score = float("-inf")
        moves = valid_moves(john_position, environment, [t1000_position] + other_position)
        if not moves:
            return john_evaluate_state(john_position, t1000_position, environment)
        for move in moves:
            score = john_minimax(move, t1000_position, depth - 1, False, environment, other_position)
            best_score = max(best_score, score)
        return best_score
    else:
        best_score = float("inf")
        moves = valid_moves(t1000_position, environment,[john_position] + other_position)
        if not moves:
            return john_evaluate_state(john_position, t1000_position, environment)
        for move in moves:
            score = john_minimax(john_position, move, depth - 1, True, environment, other_position)
            best_score = min(best_score, score)
        return best_score


def choosing_john_minimax(john_position, t1000_position, environment,other_agents, depth=2):
    other_position = [
        agent.position for agent in other_agents
        if agent.name != "T-1000" and agent.is_alive()
    ]
    moves = valid_moves(john_position, environment, [t1000_position] + other_position)
    best_move = None
    best_score = float("-inf")
    for move in moves:
        score = john_minimax(move, t1000_position, depth - 1, False, environment, other_position)
        if score > best_score:
            best_score = score
            best_move = move
    print(f"John minimax selected: {best_move} | score: {best_score}")
    return best_move


