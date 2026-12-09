
from environment.grid import Environment
from agents.john_connor import john_conner
from agents.t800 import T_800
from agents.t1000 import T_1000


def main():
    environment = Environment(20, 20)

    # environment.obstacles_block(20)
    john = john_conner((1, 1))
    t800 = T_800((3, 3))
    t1000 = T_1000((5, 5))
    john_start_health = john.health
    t800_start_health = t800.health
    t1000_start_health = t1000.health
    agents = [john,t800, t1000]
    occupied_position = {agent.position for agent in agents}
    environment.safe_zone_location(3, occupied_position)
    environment.obstacles_block(20, occupied_position)
    print("safe zone: ", environment.safe_zone)
    print("obstacles: ", environment.grid)
    turns_survived = 0
    for turn in range(50):
        print(f"\n--- TURN {turn + 1} ---")
        turns_survived =turn + 1
        for agent in agents:
            other_agents = [
                other for other in agents
                if other != agent and other.is_alive()
            ]
            if not agent.is_alive():
                continue
            if agent.name == "john conner":
                result = agent.john_action(other_agents, environment)
            elif agent.name == "T-800":
                 result = agent.t_800_action(other_agents, environment)
            elif agent.name == "T-1000":
                result = agent.t1000_action(other_agents, environment)
            print(f"{agent.name}: {result}")
            print(f"Position: {agent.position} | Health: {agent.health}")
        if not john.is_alive():
            print("\nT-1000 wins. John Connor died.")
            break
        if john.position in environment.safe_zone:
            print("\nT-800 wins. John Connor reached safety.")
            break
        if not t1000.is_alive():
            print("\nT-800 and John win. T-1000 has died.")
            break
    else:
        print("\nTime limit reached. Simulation ended.")

    print("\n PERFORMANCE METRICS")
    print(f"Turns survived: {turns_survived}")
    print(f"John health: {john.health}")
    print(f"T-800 health: {t800.health}")
    print(f"T-1000 health: {t1000.health}")
    print(f"John survival: {john.is_alive()}")
    print(f"T-1000 eliminated: {not t1000.is_alive()}")
    print(f"John damage taken: {john_start_health - john.health}")
    print(f"T-800 damage taken: {t800_start_health - t800.health}")
    print(f"T-1000 damage taken: {t1000_start_health - t1000.health}")
    print("\nSimulation finished")


if __name__ == "__main__":
    main()
