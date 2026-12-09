from ai.fuzzy_logic import assess_threat, john_rules
from ai.utility import select_best_score
from ai.distance import calculate_distacnce
from ai.pathfinding import astar
from agents.base_agent import Agent
from ai.minimax import choosing_john_minimax
import random

class john_conner(Agent):
    def __init__(self, position):
        super().__init__("john conner", 100, 100, position, 5, 1,10)
        self.state = "exploring"

    def move_choice(self, detected_agents, environment, other_agents):
        for agent in detected_agents:
            if agent.name == "T-1000":
                return self.calculate_escape(agent, other_agents, environment)
        return self.exploring(other_agents, environment)

    def john_action(self, other_agents, environment):
        detected_agents = self.perceive(other_agents, environment)
        detected_t1000 = None
        for agent in detected_agents:
            if agent.name == "T-1000":
                detected_t1000 = agent
        if detected_t1000 is not None:
            distance = calculate_distacnce(self.position, detected_t1000.position)
            threat = assess_threat(distance, detected_t1000.attack_damage, 30)
        else:
            threat = {
                "high": 0,
                "medium": 0,
                "low": 1
            }
        scores = john_rules(self.health, self.max_health, threat)
        decision = select_best_score(scores)
        if decision == "seek safety":
            self.state = "seeking_safety"
            if detected_t1000 is not None:
                decision = choosing_john_minimax(self.position, detected_t1000.position, environment, other_agents, depth=2)
                if decision is None:
                    safe_zone = self.choice_safe_zone(other_agents, environment)
                    if safe_zone is not None:
                        path = astar(environment, self.position, safe_zone, other_agents)
                        if path is not None and len(path) > 1:
                            decision = path[1]
                        else:
                            decision = self.move_choice(detected_agents, environment, other_agents)
                    else:
                        decision = self.move_choice(detected_agents, environment, other_agents)
            else:
                safe_zone = self.choice_safe_zone(other_agents, environment)
                if safe_zone is not None:
                    path = astar(environment, self.position, safe_zone, other_agents)
                    if path is not None and len(path) > 1:
                        decision = path[1]
                    else:
                        decision = self.move_choice(detected_agents, environment, other_agents)
                else:
                    decision = self.move_choice(detected_agents, environment, other_agents)
        elif decision == "evade":
            self.state = "evading"
            if detected_t1000 is not None:
                decision = choosing_john_minimax(self.position, detected_t1000.position, environment, other_agents, depth=2)
            else:
                decision = self.exploring(other_agents, environment)
        elif decision == "explore":
            self.state = "exploring"
            decision = self.exploring(other_agents, environment)
        if decision is None:
            return "john has no available moves"
        move = self.move(decision, environment, other_agents)
        if move:
            return f"john moved successfully. state: {self.state}"
        else:
            return "john failed to move"

    def get_neighbours(self):
        column,row = self.position
        neighbours = [
            (column -1, row - 1),
            (column, row - 1),
            (column + 1, row - 1),
            (column -1, row),
            (column + 1, row),
            (column -1, row + 1),
            (column, row + 1),
            (column + 1, row + 1)
        ]
        return neighbours

    def get_valid_neighbour(self,other_agents, environment):
        valid_neighbour = []
        occupied_position =[agent.position for agent in other_agents]
        for position in self.get_neighbours():
            column, row = position
            if environment.is_valid_position(column, row):
                if environment.grid[row][column] == 0:
                    if position not in occupied_position:
                        valid_neighbour.append(position)
        return valid_neighbour

    def calculate_escape(self, enemy, other_agents, environment):
        valid_position = self.get_valid_neighbour(other_agents, environment)
        safe = None
        greatest_position = -1
        for position in valid_position:
            distance = calculate_distacnce(position,enemy.position)
            if distance > greatest_position:
                greatest_position = distance
                safe = position
        if safe is None:
            return self.exploring(other_agents, environment)
        return safe

    def exploring(self, other_agents, environment):
        valid_position = self.get_valid_neighbour(other_agents, environment)
        if not valid_position:
            for row in range(environment.height):
                for column in range(environment.width):
                    if environment.grid[row][column] == 1:
                        continue
                    position = (column, row)
                    if position in [agent.position for agent in other_agents]:
                        continue
                    path = astar(environment, self.position, position, other_agents)
                    if path is not None and len(path) > 1:
                        return path[1]
            return None
        picking_position = random.choice(valid_position)
        return picking_position

    def update_state(self, detected_agents):
        if self.health <= 40:
            self.state = "seeking_safety"
            return self.state
        for agent in detected_agents:
            if agent.name == "T-1000":
                self.state = "evading"
                return self.state
        self.state = "exploring"
        return self.state

    def get_safe_zone(self, other_agents, environment):
        available_zone = []
        occupied_position = [agent.position for agent in other_agents]
        for zone in environment.safe_zone:
            if zone not in occupied_position:
                available_zone.append(zone)
        return available_zone

    def choice_safe_zone(self, other_agents,environment):
        available_zone = self.get_safe_zone(other_agents, environment)
        shortest_path = None
        new_zone = None
        for zone in available_zone:
            path = astar(environment, self.position, zone, other_agents)
            if path is not None:
                if shortest_path is None or len(path) < len(shortest_path):
                    shortest_path = path
                    new_zone = zone
        return new_zone