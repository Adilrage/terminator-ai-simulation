import random
from ai.fuzzy_logic import assess_threat, t1000_rules
from ai.utility import select_best_score
from ai.distance import calculate_distacnce
from ai.pathfinding import astar, get_neighbours
from agents.base_agent import Agent
from ai.minimax import choosing_minimax

class T_1000(Agent):
    def __init__(self, position):
        super().__init__("T-1000", 200,150, position, 7,1.5 , 25)
        self.state = "searching for john"
        self.previous_position = None

    # behaviour & fsm: searching for, pursing and attacking john

    def move_choice(self, detected_agents):
        detected_john = None
        for agent in detected_agents:
            if agent.name == "john conner":
                detected_john = agent
        if detected_john is not None:
            distance =  calculate_distacnce(detected_john.position, self.position)
            return distance
        return None

    def t1000_action(self, other_agents, environment):
        detected_agents = self.perceive(other_agents, environment)
        target = self.target_selection(detected_agents)
        detected_john = None
        for agent in detected_agents:
            if agent.name == "john conner":
                detected_john = agent
        if detected_john is not None:
            distance = calculate_distacnce(self.position, detected_john.position)
            threat = assess_threat(distance, self.attack_damage, 30)
            scores = t1000_rules(detected_john.health, detected_john.max_health, threat)
            decision = select_best_score(scores)
            if decision == "attack" and target is None:
                decision = "pursue"
        else:
            decision = "search"
        if decision == "search":
            self.state = "searching for john"
            decision = self.searching(environment, other_agents)
            print(f"T-1000 search selected: {decision}")
        elif decision == "pursue":
            self.state = "pursuing john"
            if detected_john is not None:
                decision = choosing_minimax(self.position, detected_john.position, environment, other_agents, depth=2)
                if decision is None:
                    decision = self.searching(environment, other_agents)
        elif decision == "attack":
            if target is not None:
                self.state = "attacking"
                attacked = self.combat_mode(target, self.attack_range, self.attack_damage)
                if attacked:
                    return f"T-1000 attacked {target.name}. HEALTH: {target.health}"
                return "T-1000 could not attack target"
        if decision is None:
            return "T-1000 has no avaiable moves"
        old_position = self.position
        moved = self.move(decision, environment, other_agents)
        if moved:
            self.previous_position = old_position
            return f"T-1000 successfully moved. state: {self.state}"
        return "T-1000 failed to move"


    def update_state(self, detected_john, target):
        if target is not None:
            self.state = "attacking"
        elif detected_john is not None:
            self.state = "pursuing john"
        else:
            self.state = "searching for john"
        return self.state

    def searching(self, environment, other_agents):
        valid_position = []
        occupied_position = [agent.position for agent in other_agents]
        for position in get_neighbours(self.position):
            column, row = position
            if not environment.is_valid_position(column, row):
                continue
            if environment.grid[row][column] == 1:
                continue
            if position in occupied_position:
                continue

            valid_position.append(position)
        new_position = [
            position for position in valid_position
            if position != self.previous_position
        ]
        if new_position:
            return random.choice(new_position)
        elif valid_position:
            return random.choice(valid_position)
        for row in range(environment.height):
            for column in range(environment.width):
                position = (column, row)
                if environment.grid[row][column] == 1:
                    continue
                if position in occupied_position:
                    continue
                path = astar(environment, self.position, position, other_agents)
                if path is not None and len(path) > 1:
                    return path[1]
        return None

    
    def target_selection(self, detected_agents):
        detected_john = None
        detected_t800 = None
        for agent in detected_agents:
            if agent.name == "john conner":
                detected_john = agent
            elif agent.name == "T-800":
                detected_t800 = agent
        if detected_john is not None:
            distance =  calculate_distacnce(self.position, detected_john.position)
            if distance <=  self.attack_range:
                return detected_john
        if detected_t800 is not None:
            distance = calculate_distacnce(self.position, detected_t800.position)
            if distance <= self.attack_range:
                return detected_t800    
        return None