# Simple Gravitational N-Body Simulation

## Project Description

This project is a basic $N$-body physics simulation that models **gravitational interactions** 
between celestial bodies ("nodes") on a 2D screen. It uses **Python's `pygame`** for 
visualization and interaction, and **`numpy`** for vector physics calculations.

The simulation loads initial body data (position, velocity, mass) from a **`data.csv`** file 
and introduces a large, **unmovable central body** (a star) around which the other nodes 
orbit and interact. The movement of the nodes is based on the classical inverse-square law of 
gravity ($F = G\frac{m_1 m_2}{r^2}$).

Key features include:

  * Dynamic gravitational force calculation.
  * Interactive node selection and highlighting using the mouse.
  * Simple keyboard controls for managing selected nodes.

-----

## Prerequisites

You need **Python 3.x** and the following libraries installed:

| Dependency | Installation Command |
| :--- | :--- |
| `pygame` | `pip install pygame` |
| `numpy` | `pip install numpy` |

-----

## Installation and Setup

1.  **File Placement:** Place all project files (`main.py`, `sim.py`, `node.py`, `constants.py`) into one directory.
2.  **Data File:** Create a **`data.csv`** file in the same directory. This file must contain 
the initial parameters for the simulated bodies.

### $\text{data.csv}$ Format

The CSV must include a header row, followed by node data. Each row needs five comma-separated 
values:

| Index | Name | Description |
| :--- | :--- | :--- |
| 0 | `x` | Initial horizontal position. |
| 1 | `y` | Initial vertical position. |
| 2 | `vx` | Initial velocity in the $x$ direction. |
| 3 | `vy` | Initial velocity in the $y$ direction. |
| 4 | `mass\_multiplier` | A float that determines the body's mass relative to the base unit defined in `constants.py`. |

**Example $\text{data.csv}$ content:**

```csv
x,y,vx,vy,mass_multiplier
200,300,0,-5,0.5
1000,300,0,5,0.8
```

-----

## Running the Simulation

Execute the main script from your terminal:

```bash
python main.py
```

This will launch the $\text{pygame}$ window and start the simulation.

-----

## Usage Examples

### Controls

The simulation uses mouse and keyboard input for interaction:

| Action | Control | Description |
| :--- | :--- | :--- |
| **Select Node** | Left Mouse Click on a node | Highlights the node (changes its color) and adds it to the selection list. |
| **Clear Selection** | **C** key | Removes the highlight and clears the list of selected nodes. |
| **Print Node Info** | **P** key | Prints the position information of all selected nodes to the console, then clears the selection. |
| **Quit** | Window Close Button (X) | Closes the simulation window. |

### Configuration

Physics constants can be adjusted in the **`constants.py`** file:

  * **`GRAVITATIONAL_CONSTANT`**: The value of $G$.
  * **`MASS_OF_EARTH`**: The base mass unit used for calculating the node masses.
  * **`MAX_GRAVITATIONAL_FORCE`**: A limit on the force applied to prevent simulation instability.

-----

