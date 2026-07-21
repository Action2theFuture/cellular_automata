# Cellular Automata

A real-time **Cellular Automaton** simulation of Conway's *Game of Life*, rendered with [pygame-ce](https://pyga.me/). Run a single file and the simulation bootstraps its own virtual environment, installs its dependency, and launches a full-screen grid of living cells.

![Game of Life](https://upload.wikimedia.org/wikipedia/commons/e/e5/Gospers_glider_gun.gif)

## Features

- **Zero-setup launch** — `run.py` automatically creates a local `venv`, installs `pygame-ce`, and relaunches itself inside it. No manual environment setup required.
- **Conway's Game of Life** running on a large `2650 × 1440` canvas with 5&nbsp;px cells.
- **Toroidal (wrap-around) grid** — edges wrap, so patterns that leave one side reappear on the other.
- **Interactive controls** — pause, reset, and quit while the simulation runs.
- **Cross-platform** — works on macOS, Linux, and Windows.

## Requirements

- **Python 3.9+** (tested with Python 3.14, which is why `pygame-ce` is used instead of classic `pygame`).
- An internet connection on first run, so the dependency can be installed.

## Getting Started

Clone the repository and run the single entry-point script:

```bash
git clone <your-repo-url>
cd cellular_authmata
python3 run.py
```

On the first run you will see:

```
📦 Creating a virtual environment (venv) inside the project folder...
⚡ Installing / verifying pip and the pygame-ce library...
🚀 Environment ready! Starting the simulation...
```

The script then relaunches itself inside the virtual environment and opens the simulation window. On later runs it reuses the existing `venv`.

## Controls

| Key           | Action                          |
| ------------- | ------------------------------- |
| `Space`       | Pause / resume the simulation   |
| `R`           | Reset with a new random grid    |
| `Esc`         | Quit                            |
| Close window  | Quit                            |

## How It Works

The simulation implements the classic **Game of Life** rules on a 2D grid where each cell is either *alive* (`1`) or *dead* (`0`):

1. A **living** cell with **2 or 3** living neighbors survives to the next generation.
2. A **dead** cell with **exactly 3** living neighbors becomes alive (reproduction).
3. All other cells die or stay dead (underpopulation or overpopulation).

Neighbors are counted across all 8 surrounding cells, and the grid wraps around its edges (a *toroidal* topology), so the simulation has no hard borders.

### Configuration

A few constants near the top of `run.py` control the look and feel:

| Constant       | Default        | Description                           |
| -------------- | -------------- | ------------------------------------- |
| `WIDTH, HEIGHT`| `2650, 1440`   | Window resolution in pixels           |
| `CELL_SIZE`    | `5`            | Size of each cell in pixels           |
| `FPS`          | `30`           | Simulation / rendering frame rate     |
| `COLOR_BG`     | `(10, 10, 15)` | Background color                      |
| `COLOR_ALIVE`  | `(0, 255, 180)`| Color of living cells                 |

The initial population density can be changed via the `alive_prob` argument of `create_grid()` (default `0.25`, i.e. ~25% of cells start alive).

## Project Structure

```
cellular_authmata/
├── run.py      # Bootstrapper + full Game of Life simulation
└── README.md
```

## License

Add your preferred license here (e.g. MIT).
