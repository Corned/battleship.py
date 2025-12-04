# Battleship

This file was generated with Gemini 3 Pro (High) for testing purposes.

A terminal-based Battleship game implemented in Python. Play against the CPU in a classic naval combat strategy game.

## Features

*   **Single Player vs CPU**: Test your strategy against a computer opponent.
*   **Randomized Board**: Ships are placed randomly at the start of each game.
*   **Interactive Terminal UI**: Clear visual representation of the board, hits (`X`), misses (`o`), and ships (`#`).
*   **Smart Feedback**: Immediate feedback on hits, misses, and sunk ships.
*   **Sinking Mechanics**: When a ship is sunk, the surrounding area is automatically revealed/cleared.

## Getting Started

### Prerequisites

*   Python 3.x
*   [uv](https://github.com/astral-sh/uv) (optional, for dependency management/running)

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd battleship.py
    ```

### Running the Game

You can run the game directly with Python:

```bash
python main.py
```

Or using `uv`:

```bash
uv run main.py
```

## How to Play

1.  The game starts with a 10x10 grid.
2.  Enter coordinates (e.g., `A5`, `J10`) to attack the enemy board.
3.  The board updates with:
    *   `X`: Hit
    *   `o`: Miss
    *   `·`: Unknown
4.  Sink all enemy ships to win!
5.  Enter `q` at any time to quit.

## Implementation Details

The project is structured into several modular classes to separate concerns:

*   **`Game`** (`Game.py`): The main controller class that manages the game loop, user input, and game flow.
*   **`State`** (`State.py`): Represents the game state, including the board size, ship placements, and recorded attacks. It handles the logic for receiving attacks and checking for game over conditions.
*   **`Ship`** (`Ship.py`): Defines a ship with a name, position, size, and hit status. It includes logic for checking if it's sunk and calculating its occupied coordinates.
*   **`Coordinate`** (`Coordinate.py`): A utility class for handling (x, y) coordinates, supporting vector arithmetic and equality checks.

### Class Diagram

![Class Diagram](class_diagram.md)