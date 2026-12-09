import environment
from ai.distance import calculate_distacnce
class Agent:
    def __init__(self, name, health, energy, position, sensor_range, attack_range, attack_damage):
        self.name = name
        self.health = health
        self.energy = energy
        self.position = position
        self.sensor_range = sensor_range
        self.attack_range = attack_range
        self.attack_damage = attack_damage
        self.max_health = health

    def take_damage(self, damage):
        self.health -= damage

    def is_alive(self):
        return self.health > 0


    def move(self, new_position, environment, other_agents=None):
        if new_position is None:
            return False
        column, row = new_position
        if not environment.is_valid_position(column, row):
            return False
        if environment.grid[row][column] == 1:
            return False
        if other_agents is not None:
            for agent in other_agents:
                if agent.position == new_position:
                    return False
        if self.energy <= 0:
            return False
        self.position = new_position
        self.energy -= 1
        return True

    def perceive(self, other_agents, environment):
        detected_agents = []
        for agent in other_agents:
            distance = calculate_distacnce(self.position, agent.position)
            
            if distance <= self.sensor_range and environment.line_of_sight(self.position, agent.position):
                detected_agents.append(agent)
        return detected_agents

    def combat_mode(self,target, attack_range, damage):
        if target is None:
            return False
        if not target.is_alive():
            return False
        distance = calculate_distacnce(self.position, target.position)
        if distance <= self.attack_range:
            target.take_damage(self.attack_damage)
            return True
        return False
    

