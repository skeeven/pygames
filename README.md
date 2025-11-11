
# Pygames

A collection of simple, self-contained simulation and arcade games built with Python and Pygame.

## Overview

This repository provides several playable games and tycoon simulators. Each game can be run independently and is designed for learning, experimenting, or just having fun with Pygame-based projects.

## Games Included

- **LastSurvivor.py**  
  An action arcade game where you control a shooter to defend against waves of zombies, collect powerups, and survive as long as possible.  
  Start the game with:
  ```sh
  python LastSurvivor.py
  ```
  - Move left/right with arrow keys or A/D
  - Auto shoot and upgrade by collecting power-ups
  - Survive waves of normal, tank, and boss zombies

- **LemonadeStand.py**  
  A tycoon/idle-style game where you manage a lemonade stand, serve customers, upgrade your business, and maximize profit.  
  Start the game with:
  ```sh
  python LemonadeStand.py
  ```
  - Serve incoming customers, upgrade your stand, and earn money
  - Click upgrade buttons to improve stand features and automation

- **businesstycoon.py**  
  A business simulation game. Collect lemons, serve customers, upgrade to new businesses (coffee shop, restaurant), automate processes, and build your empire.  
  Start the game with:
  ```sh
  python businesstycoon.py
  ```
  - Click to move your player, interact with trees, stands, and collect money
  - Buy upgrades for automation and new businesses

- **idletycon.py**  
  Idle incremental tycoon game. Purchase businesses, upgrade them for more automated income, and build a business empire.
  Start the game with:
  ```sh
  python idletycon.py
  ```
  - Buy new types of businesses (coffee shop, tech startup, etc.)
  - Upgrade for greater passive income

## Requirements

- Python 3.8+
- Pygame (2.0+ recommended)

Install dependencies with:
```sh
pip install pygame
```

## How to Run

Each game is a standalone script. Run them with:

```sh
python <gamefile.py>
```
Replace `<gamefile.py>` with one of the scripts (e.g. `LastSurvivor.py`, `LemonadeStand.py`, `businesstycoon.py`, `idletycon.py`).

No external assets are required; each script runs as-is if dependencies are installed.

## Directory Structure

```
pygames/
├── LastSurvivor.py      # Zombie shooting arcade game
├── LemonadeStand.py     # Lemonade stand tycoon/clicker game
├── businesstycoon.py    # Multi-business tycoon/empire simulator
├── idletycon.py         # Idle/clicker tycoon game
```

(Other directories such as `.idea/` are for IDE settings and not needed for running these games.)

## Contributing

- Code cleanups, feature additions, variant games, and bug fixes are welcome!
- Please ensure code is readable, commented, and each game is self-contained.

## License

No explicit license file provided. If contributing, ask the maintainer about open source licensing.

---

Happy gaming and learning!
````
