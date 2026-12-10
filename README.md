# Terminator 2: AI Multi-Agent Simulation

## Project Overview

This project is a Python-based multi-agent AI simulation inspired by *Terminator 2: Judgment Day*.

The simulation takes place in a 20 × 20 grid environment containing obstacles and safe zones. Three autonomous agents interact with the environment and make decisions based on their objectives, surroundings and internal states.

The main objective is for John Connor to survive and reach safety while the T-800 protects him and the T-1000 attempts to eliminate him.

## Agents

### John Connor
- Operates as the target and survivor.
- Attempts to reach a safe zone.
- Uses pathfinding and decision-making algorithms to avoid threats.
- Responds to nearby enemies and changes in health.

### T-800
- Operates as John's guardian.
- Attempts to protect John from the T-1000.
- Uses threat assessment and decision-making to determine whether to protect, attack, follow or retreat.
- Considers its own health and John's condition.

### T-1000
- Operates as the adversary.
- Attempts to locate, pursue and eliminate John Connor.
- Uses search behaviour and adversarial decision-making to pursue its objective.

## AI Techniques and Algorithms

The project implements several artificial intelligence techniques:

- **Finite State Machines (FSM):** Manage agent behaviours and transitions between different states.
- **A* Pathfinding:** Finds routes through the grid while considering obstacles.
- **Fuzzy Logic:** Evaluates conditions such as health, distance and threat levels.
- **Utility-Based Decision Making:** Scores available actions and selects an appropriate decision.
- **Minimax:** Supports adversarial decision-making between competing agents.
- **Multi-Agent Systems:** Allows autonomous agents with different objectives to interact within a shared environment.

## Environment

The simulation uses a 20 × 20 grid.

Environment features include:
- Randomly generated obstacles.
- Multiple safe zones.
- Grid boundaries.
- Agent positions and movement restrictions.
- Collision prevention.
- Line-of-sight detection.

Each agent has individual health, energy, attack range and attack damage attributes.

## Graphical User Interface

The project includes a graphical interface developed using Python's Tkinter library.

The GUI displays:
- The 20 × 20 simulation grid.
- Obstacles and safe zones.
- John Connor, T-800 and T-1000.
- Agent health and energy.
- Simulation progress.
- Simulation outcomes.

The graphical interface supports starting, stepping through and resetting simulations.

## Performance Evaluation

The simulation records performance information to evaluate agent behaviour and simulation outcomes.

Metrics include:
- Number of turns survived.
- Remaining agent health.
- Agent damage taken.
- John Connor's survival.
- Whether the T-1000 was eliminated.
- Simulation termination outcome.

Testing includes successful escapes, controlled elimination scenarios and simulations with different agent configurations.

## Project Structure

```text
terminator-ai-simulation/
│
├── src/
│   ├── agents/
│   │   ├── base_agent.py
│   │   ├── john_connor.py
│   │   ├── t800.py
│   │   └── t1000.py
│   │
│   ├── ai/
│   │   ├── distance.py
│   │   ├── fuzzy_logic.py
│   │   ├── minimax.py
│   │   ├── pathfinding.py
│   │   └── utility.py
│   │
│   ├── environment/
│   │   └── grid.py
│   │
│   ├── simulation/
│   │   └── gui.py
│   │
│   ├── main.py
│   └── gui_main.py
│
├── tests/
├── results/
├── docs/
└── README.md
```

## Requirements

- Python 3.12 or later.
- Tkinter.
- Standard Python libraries.

No external AI frameworks are required.

## Running the Project

Open a terminal in the project root directory.

### Console Simulation

Run:

```powershell
python src/main.py
```

This starts the simulation in the terminal and displays agent decisions, movements and performance metrics.

### Graphical Simulation

Run:

```powershell
python src/gui_main.py
```

This opens the Tkinter graphical interface.

## Simulation Outcomes

The simulation has several possible termination conditions:

1. John Connor reaches a safe zone.
2. John Connor is eliminated.
3. The T-1000 is eliminated.
4. The maximum turn limit is reached.

The results depend on agent decisions, environmental obstacles and generated safe-zone locations.

## Author

Adil Rage

BSc (Hons) Computer Science

St Mary's University

## Project Purpose

This project demonstrates the application of artificial intelligence concepts through autonomous multi-agent behaviour, pathfinding, adversarial search, fuzzy reasoning and performance evaluation in a simulated environment.