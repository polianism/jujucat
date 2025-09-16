# A aventura do gatinho João

This is a simple 2D platformer game created with Python and Pygame. The game follows the adventures of a kitten named João, who jumps through levels, collects items, and avoids enemies.

## Features

*   **Player Movement:** Basic platformer controls (left, right, jump).
*   **Collectibles:** Collect pizzas and donuts to increase your score.
*   **Enemies:** Avoid enemies to stay alive.
*   **Power-ups:** Collect power-ups for special abilities like health, speed boosts, and double jumps.
*   **Multiple Levels:** The game features several levels of increasing difficulty.
*   **Game States:** Includes a main menu, pause screen, game over screen, and victory screen.
*   **Music:** Background music to enhance the gameplay experience.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/joaothallis/jujucat.git
    cd jujucat
    ```

2.  **Install dependencies:**
    This project requires the `pygame` library. You can install it using pip:
    ```bash
    pip install pygame
    ```
    Alternatively, if you are using Nix, you can use the following command to start a shell with the required dependencies:
    ```bash
    nix-shell -p python313Packages.pygame
    ```

## Usage

To run the game, execute the following command in the project's root directory:

```bash
python jujucatgame.py
```

## Controls

*   **Left Arrow:** Move left
*   **Right Arrow:** Move right
*   **Spacebar:** Jump (and double jump if the power-up is collected)
*   **ESC:** Pause the game
*   **M:** Toggle music on/off
