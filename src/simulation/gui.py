import tkinter as tk
from environment.grid import Environment
from agents.john_connor import john_conner
from agents.t800 import T_800
from agents.t1000 import T_1000
from ai.pathfinding import astar

class SimulationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Terminator 2 AI Simulation")
        self.root.geometry("850x850")
        self.cell_size = 30
        self.width = 20
        self.height = 20
        self.turn = 0
        self.max_turns = 50
        self.running = False
        self.finished = False

        self.canvas = tk.Canvas(
            root,
            width=self.width * self.cell_size,
            height=self.height * self.cell_size,
            bg="white"
        )
        self.canvas.pack(pady=10)
        self.status_label = tk.Label(root, text="Press Start to begin")
        self.status_label.pack()
        self.metrics_label = tk.Label(root, text="")
        self.metrics_label.pack(pady=5)
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        self.start_button = tk.Button(
            button_frame,
            text="Start",
            command=self.start
        )
        self.start_button.pack(side="left", padx=5)
        self.step_button = tk.Button(
            button_frame,
            text="Step",
            command=self.step
        )
        self.step_button.pack(side="left", padx=5)
        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self.reset
        )
        self.reset_button.pack(side="left", padx=5)
        self.reset()

    def reset(self):
        self.running = False
        self.finished = False
        self.turn = 0
        self.environment = Environment(20, 20)
        self.john = john_conner((1, 1))
        self.t800 = T_800((3, 3))
        self.t1000 = T_1000((5, 5))
        self.agents = [self.john, self.t800, self.t1000]
        occupied_position = {
            agent.position for agent in self.agents
        }
        self.environment.safe_zone_location(3, occupied_position)
        self.environment.obstacles_block(20, occupied_position)
        self.astar_path = []
        self.update_astar_path()
        self.john_start_health = self.john.health
        self.t800_start_health = self.t800.health
        self.t1000_start_health = self.t1000.health
        self.status_label.config(text="Simulation ready")
        self.draw_grid()
        self.update_metrics()

    def update_astar_path(self):
        safe_zones = self.environment.safe_zone
        other_agents = [
            agent for agent in self.agents
            if agent != self.john and agent.is_alive()
        ]
        possible_paths = []
        for goal in safe_zones:
            path = astar(
                self.environment,
                self.john.position,
                goal,
                other_agents
            )
            if path is not None:
                possible_paths.append(path)
        if possible_paths:
            self.astar_path = min(
                possible_paths,
                key=len
            )
        else:
            self.astar_path = []

    def draw_grid(self):
        self.canvas.delete("all")
        for row in range(self.height):
            for column in range(self.width):
                x1 = column * self.cell_size
                y1 = row * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                colour = "white"
                if self.environment.grid[row][column] == 1:
                    colour = "black"
                if (column, row) in self.environment.safe_zone:
                    colour = "lightgreen"
                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=colour,
                    outline="grey"
                )
        if self.astar_path:
            for position in self.astar_path[1:-1]:
                column, row = position
                x1 = column * self.cell_size
                y1 = row * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill="lightblue",
                    outline="blue"
                )

            start_column, start_row = self.astar_path[0]
            self.canvas.create_rectangle(
                start_column * self.cell_size,
                start_row * self.cell_size,
                (start_column + 1) * self.cell_size,
                (start_row + 1) * self.cell_size,
                fill="lightgreen",
                outline="green"
            )

            goal_column, goal_row = self.astar_path[-1]
            self.canvas.create_rectangle(
                goal_column * self.cell_size,
                goal_row * self.cell_size,
                (goal_column + 1) * self.cell_size,
                (goal_row + 1) * self.cell_size,
                fill="tomato",
                outline="red"
            )

        self.draw_agent(self.john, "blue", "J")
        self.draw_agent(self.t800, "orange", "800")
        self.draw_agent(self.t1000, "red", "1000")

    def draw_agent(self, agent, colour, label):
        if not agent.is_alive():
            return
        column, row = agent.position
        x1 = column * self.cell_size
        y1 = row * self.cell_size
        x2 = x1 + self.cell_size
        y2 = y1 + self.cell_size
        self.canvas.create_oval(
            x1 + 3, y1 + 3, x2 - 3, y2 - 3,
            fill=colour,
            outline="black"
        )
        self.canvas.create_text(
            (x1 + x2) / 2,
            (y1 + y2) / 2,
            text=label,
            fill="white",
            font=("Arial", 8, "bold")
        )

    def update_metrics(self):
        metrics = (
            f"Turn: {self.turn}/{self.max_turns}\n"
            f"John: Health {self.john.health}, Energy {self.john.energy}\n"
            f"T-800: Health {self.t800.health}, Energy {self.t800.energy}\n"
            f"T-1000: Health {self.t1000.health}, Energy {self.t1000.energy}"
        )
        self.metrics_label.config(text=metrics)

    def step(self):
        if self.finished:
            return
        self.turn += 1
        for agent in self.agents:
            if not agent.is_alive():
                continue
            other_agents = [
                other for other in self.agents
                if other != agent and other.is_alive()
            ]
            if agent.name == "john conner":
                result = agent.john_action(other_agents, self.environment)
            elif agent.name == "T-800":
                result = agent.t_800_action(other_agents, self.environment)
            elif agent.name == "T-1000":
                result = agent.t1000_action(other_agents, self.environment)
        self.update_astar_path()
        self.draw_grid()
        self.update_metrics()
        self.check_result()

    def check_result(self):
        if not self.john.is_alive():
            self.finish("T-1000 wins. John Connor died.")
        elif self.john.position in self.environment.safe_zone:
            self.finish("T-800 wins. John reached safety.")
        elif not self.t1000.is_alive():
            self.finish("T-800 and John win. T-1000 eliminated.")
        elif self.turn >= self.max_turns:
            self.finish("Time limit reached.")

    def finish(self, message):
        self.finished = True
        self.running = False
        self.status_label.config(text=message)

    def start(self):
        if self.finished or self.running:
            return
        self.running = True
        self.run_simulation()

    def run_simulation(self):
        if self.running and not self.finished:
            self.step()
            if self.running and not self.finished:
                self.root.after(500, self.run_simulation)


if __name__ == "__main__":
    root = tk.Tk()
    app = SimulationGUI(root)
    root.mainloop()
