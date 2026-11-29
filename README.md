# Donkey Kong – Python remake 🎮

A playable remake of the first level of the arcade classic **Donkey Kong**, written in **Python** with an object-oriented design and covered by **unit tests**.

University project for the first-year programming course at the **University of Parma** (2023).

![Gameplay](docs/gameplay.png)

## Features

- **Mario** can walk, jump and climb ladders, with collision detection against platforms and ladders
- **Barrels** roll along the platforms, randomly go down ladders and are spawned at random intervals
- **Fire barrel**: barrels reaching the oil drum can catch fire and start climbing back up
- **Win / lose conditions**: reach the top of the level to win, get hit by a barrel and it's game over
- **Level loaded from a text file** (`piattaforme.txt`), parsed with regular expressions
- **Sprite animations** using clips from a single sprite sheet

## Controls

| Key | Action |
|---|---|
| ← → | Move left / right |
| ↑ ↓ | Climb up / down a ladder |
| Space | Jump |

## Design

Every game element implements a common `Actor` interface (`move`, `pos`, `size`, `sprite`) and lives in an `Arena` that updates each actor every frame and detects collisions between them.

| Class | Role |
|---|---|
| `Mario` | Player character: movement, jumping, climbing, win/lose checks |
| `Barrel` | Rolling barrels, ladder descent and fire behaviour |
| `FireBarrel` | Animated oil drum that sets barrels on fire |
| `Platform`, `Ladder` | Static level elements loaded from `piattaforme.txt` |
| `CheckVictory` | Invisible area at the top of the level that triggers the victory |
| `BounceGame` | The game arena (extends `Arena`) |
| `GUI` | Game loop, level loading, rendering and barrel spawning |

## Tests

The game logic is tested with **`unittest`** and **`unittest.mock`**: the arena, platforms and ladders are replaced by mocks, so each behaviour (moving, climbing, collisions with barrels and fire, victory, game over) is tested in isolation.

```bash
python -m unittest test -v
```

## Running the game

Requirements: Python 3.10+ and `pygame`.

```bash
pip install -r requirements.txt
python donkeykong.py
```

## Project structure

```
donkeykong.py        game logic and GUI (our code)
test.py              unit tests (our code)
piattaforme.txt      level layout: platforms and ladders
actor.py             Actor / Arena framework  ┐
g2d.py, g2d_pyodide.py   2D graphics library  ├ provided by the course
boardgame*.py        board game helpers       ┘ (Michele Tomaiuolo, GPL)
donkey-kong*.png     sprites and background
```

## Authors

- **Matteo Robustelli**
- **Filippo Miccichè**
