from ai.fuzzy_logic import assess_threat, t800_rules
from ai.utility import select_best_score
from ai.distance import calculate_distacnce
from ai.pathfinding import astar, get_neighbours
from agents.base_agent import Agent


class T_800(Agent):
    def __init__(self, position):
        super().__init__("T-800", 150,120, position, 7, 1.5, 20 )
        self.state = "following john"
        self.lowest_health = 0.3
        self.critical_health = 0.15

        #state behaviour & fsm : following john, detecting threats, protecting him

    def move_choice(self, detected_agents):
        detected_john = None
        detected_t1000 = None
        for agent in detected_agents:
            if agent.name == "john conner":
                detected_john = agent
            elif agent.name == "T-1000":
                detected_t1000 = agent
        if detected_john is not None and detected_t1000 is not None:
            distance = calculate_distacnce(detected_john.position ,detected_t1000.position)
            return distance
        return None

    
    def t_800_action(self, other_agents, environment):
        detected_agents = self.perceive(other_agents, environment)
        detected_john = None
        detected_t1000 = None
        for agent in detected_agents:
            if agent.name == "john conner":
                detected_john = agent
            elif agent.name == "T-1000":
                detected_t1000 = agent
        if detected_john is None:
            return "T-800 cannot locate John"
        if detected_t1000 is not None:
            threat_distance = calculate_distacnce(self.position, detected_t1000.position)
            threat = assess_threat(threat_distance, detected_t1000.attack_damage, 30)
        else:
            threat = {
                "high": 0,
                "medium": 0,
                "low": 1
            }
        scores = t800_rules(self.health, self.max_health, detected_john.health, detected_john.max_health, threat)
        decision = select_best_score(scores)
        movement = None
        if decision == "retreat":
            self.state = "retreating"
            path = self.find_safe_zone(other_agents, environment)
            if path is not None and len(path) > 1:
                movement = path[1]
        elif decision == "protect":
            self.state = "protecting john"
            path = self.protect_john(detected_john, other_agents, environment)
            if path is not None and len(path) > 1:
                movement = path[1]
        elif decision == "attack":
            if detected_t1000 is not None:
                self.state = "combat"
                attacked = self.combat_mode(detected_t1000, self.attack_range, self.attack_damage)
                if attacked:
                    return f"T-800 attacked T-1000. HEALTH: {detected_t1000.health}"
                self.state = "intercepting T-1000"
                interception = self.calculate_interception(detected_john, detected_t1000)
                path = astar(environment, self.position, interception, other_agents)
                if path is not None and len(path) > 1:
                    movement = path[1]
        elif decision == "follow":
            self.state = "following john"
            path = None
            for position in get_neighbours(detected_john.position):
                column, row = position
                if not environment.is_valid_position(column, row):
                    continue
                if environment.grid[row][column] == 1:
                    continue
                if position == self.position:
                    continue
                if any(agent.position == position for agent in other_agents):
                    continue
                path = astar(environment, self.position, position, other_agents)
                if path is not None and len(path) > 1:
                    movement = path[1]
                    break
        if movement is None:
            return f"T-800 has no available movement. decision: {decision}"
        if self.move(movement, environment, other_agents):
            return f"T-800 moved successfully. State: {self.state}"
        return "T-800 failed to move"


    def calculate_interception(self, john, t1000):
        john_column, john_row = john.position
        t1000_column, t1000_row = t1000.position
        column = (john_column + t1000_column) // 2
        row = (john_row + t1000_row) // 2
        return (column, row) 
    
    
    def assess_health(self):
        health_percentage = self.health / self.max_health
        if health_percentage <= self.critical_health:
            return "critical"
        elif health_percentage <= self.lowest_health:
            return "low"
        else:
            return "healthy"
    
    def find_safe_zone(self, other_agents, environment):
        occupied_position = {agent.position for agent in other_agents}
        best_path = None
        for safe_zone in environment.safe_zone:
            if safe_zone in occupied_position:
                continue
            path =  astar(environment,self.position, safe_zone, other_agents)
            if path is not None:
                if best_path is None or len(path) < len(best_path):  
                    best_path = path
        return best_path
    
    def protect_john(self,john ,other_agents, environment):
        occupied_position = {agent.position for agent in other_agents}
        best_path = None
        for neighbour in get_neighbours(john.position):
            column, row = neighbour
            if not environment.is_valid_position(column, row):
                continue
            if environment.grid[row][column] == 1:
                continue
            if neighbour in occupied_position:
                continue
            if neighbour == self.position:
                continue
            path =  astar(environment,self.position, neighbour, other_agents)
            if path is not None:
                if best_path is None or len(path) < len(best_path):
                    best_path = path
        return best_path