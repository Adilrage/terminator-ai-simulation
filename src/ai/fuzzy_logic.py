
def triangular_membership(x, a, b, c):
    if x <= a  or x >= c:
        return 0
    elif  x == b:
        return 1
    elif x < b:
        return (x -a) / (b - a)
    else:
        return (c - x)/ (c-b)

def trapezodial_membership(x, a, b,c,d):
    if x < a or x > d:
        return 0 
    elif b <= x <= c:  ##flat
        return 1
    elif x < b:
        if a == b:
            return 1
        return (x - a)/(b - a)
    else:
        if c == d:
            return 1
        return (d - x)/ (d - c)

def assess_health(health, max_health):
    health_ratio = health / max_health
    return {
        "low": trapezodial_membership(health_ratio, 0, 0, 0.2, 0.4),
        "medium": triangular_membership(health_ratio, 0.2, 0.5, 0.8),
        "high": trapezodial_membership(health_ratio, 0.6, 0.8, 1, 1)
    }

def assess_damage(damage, max_damage):
    damage_ratio = damage / max_damage
    return {
        "low": trapezodial_membership(damage_ratio, 0, 0, 0.2, 0.4),
        "medium": triangular_membership(damage_ratio, 0.2, 0.5, 0.8),
        "high": trapezodial_membership(damage_ratio, 0.6, 0.8, 1, 1)
    }

def assess_distance(distance):
    return {
        "near": trapezodial_membership(distance, 0,0,1.5, 3) ,
        "medium": triangular_membership(distance, 1, 4, 7) ,
        "far": trapezodial_membership(distance, 5 ,10, 15, 20)
    }

def assess_threat(distance, enemy_damage, max_damage):
    distance = assess_distance(distance)
    damage = assess_damage(enemy_damage, max_damage)
    return {
        "high": min(distance["near"], damage["high"]),
        "medium": min(distance["medium"], damage["medium"]),
        "low": min(distance["far"], damage["low"]),
    }

def t800_rules(t800_health,t800_max_health, john_health ,john_max_health, threat):
    t800 = assess_health(t800_health, t800_max_health)
    john = assess_health(john_health, john_max_health)
    rules ={
        "retreat": min(t800["low"], threat["high"]),
        "protect": min(john["low"], threat["high"]),
        "attack": min(t800["high"], threat["high"]),
        "follow": min(threat["low"], 0.1)
    }
    return rules

def t1000_rules(john_health, john_max_health, threat):
    rules ={
        "attack": threat["high"],
        "pursue": threat["medium"],
        "search": threat["low"],
    }
    return rules

def john_rules(health, max_health, threat):
    health_score = assess_health(health, max_health)
    rules ={
        "seek safety": health_score["low"],
        "evade": threat["high"],
        "explore": min(threat["low"], health_score["high"])
    }
    return rules

