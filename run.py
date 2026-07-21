import os
import subprocess
import sys

# --- 1. Automatic virtual environment and Pygame-ce setup ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VENV_DIR = os.path.join(BASE_DIR, "venv")


def setup_and_run():
    in_venv = sys.prefix != sys.base_prefix

    if not in_venv:
        # Create the virtual environment folder if it does not exist
        if not os.path.exists(VENV_DIR):
            print("📦 Creating a virtual environment (venv) inside the cellular_automata folder...")
            subprocess.run(
                [sys.executable, "-m", "venv", VENV_DIR], check=True
            )

        # Path to the virtual environment's Python executable per OS
        if os.name == "nt":  # Windows
            venv_python = os.path.join(VENV_DIR, "Scripts", "python.exe")
        else:  # macOS / Linux
            venv_python = os.path.join(VENV_DIR, "bin", "python")

        # Upgrade pip and install pygame-ce (Community Edition)
        print("⚡ Installing/verifying pip and the pygame-ce library...")
        subprocess.run(
            [
                venv_python,
                "-m",
                "pip",
                "install",
                "--upgrade",
                "pip",
                "setuptools",
            ],
            check=True,
        )
        # Install pygame-ce instead of pygame for Python 3.14 compatibility.
        subprocess.run(
            [venv_python, "-m", "pip", "install", "pygame-ce"], check=True
        )

        print("🚀 Virtual environment ready! Starting the simulation...\n")
        subprocess.run([venv_python, __file__])
        sys.exit()


# Run the setup logic
setup_and_run()


# --- 2. Main Pygame simulation code (2650x1440) ---
import random
import pygame  # pygame-ce is also imported as 'import pygame'.

WIDTH, HEIGHT = 2650, 1440
CELL_SIZE = 5  # Cell size (px)
FPS = 30

GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

COLOR_BG = (10, 10, 15)
COLOR_ALIVE = (0, 255, 180)


def create_grid(alive_prob=0.25):
    return [
        [1 if random.random() < alive_prob else 0 for _ in range(GRID_WIDTH)]
        for _ in range(GRID_HEIGHT)
    ]


def update_grid(grid):
    new_grid = [
        [0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)
    ]
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            neighbors = 0
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    nx = (x + dx) % GRID_WIDTH
                    ny = (y + dy) % GRID_HEIGHT
                    neighbors += grid[ny][nx]

            if grid[y][x] == 1 and neighbors in (2, 3):
                new_grid[y][x] = 1
            elif grid[y][x] == 0 and neighbors == 3:
                new_grid[y][x] = 1
    return new_grid


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(
        f"Cellular Automata - Game of Life ({WIDTH}x{HEIGHT})"
    )
    clock = pygame.time.Clock()

    grid = create_grid(0.25)
    paused = False

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    grid = create_grid(0.25)

        if not paused:
            grid = update_grid(grid)

        screen.fill(COLOR_BG)
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                if grid[y][x] == 1:
                    rect = (
                        x * CELL_SIZE,
                        y * CELL_SIZE,
                        CELL_SIZE - 1,
                        CELL_SIZE - 1,
                    )
                    pygame.draw.rect(screen, COLOR_ALIVE, rect)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
