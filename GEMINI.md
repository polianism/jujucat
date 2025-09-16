# GEMINI.md

## Project Overview

This project is a 2D platformer game named "A aventura do gatinho João" (The adventure of the kitten João). It is built using Python and the `pygame` library. The game features an anime-style cat as the protagonist who navigates through multiple levels, collecting items like pizzas and donuts for points, while avoiding enemies. The game includes power-ups such as health boosts, speed boosts, and double jumps. It has a menu, pause, game over, and victory screens. The visual assets are currently placeholders drawn with `pygame` shapes, and it includes background music from a `.wav` file. The in-game text is in Portuguese.

## Building and Running

This is a Python project that uses the `pygame` library.

### Prerequisites

- Python 3.x
- `pygame` library

### Installation

1.  **Install `pygame`:**
    If you don't have `pygame` installed, you can install it using pip:
    ```bash
    pip install pygame
    ```

### Running the Game

1.  **Execute the Python script:**
    Run the game from the root directory of the project using the following command:
    ```bash
    python jujucatgame.py
    ```

## Development Conventions

*   **Language:** The code is written in Python. The in-game text and comments are in Portuguese.
*   **Libraries:** The primary and only external dependency is `pygame`.
*   **Structure:** The entire game logic is contained within a single file, `jujucatgame.py`.
*   **Assets:** The game uses a single audio file, `juju17reaper.wav`, for background music. All graphical elements are procedurally drawn using `pygame`'s drawing functions, serving as placeholders.
*   **Game States:** The game is structured around a state machine with states like `MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`, and `VICTORY`.
*   **Levels:** Game levels are procedurally generated within the `create_level` function.
