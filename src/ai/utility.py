def select_best_score(action_score):
    best_action = max(action_score, key=action_score.get)
    return best_action

def multiple_rules(*scores):
    return max(scores)