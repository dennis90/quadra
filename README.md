# Quadra: Grid Control System

![Quadra: Grid Control System](assets/header.png)

A Python application for Windows that lets you control the mouse using only the keyboard, through a recursive grid overlay system.

<video src="https://github.com/user-attachments/assets/60f8e885-5b6f-47b2-a85e-b7bf9acce99c" controls></video>

## Setup

**Requirements:** Python 3.x

```bash
# Create and activate the virtualenv
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run (as Administrator — required for global hotkeys)
python main.py
```

## Building an executable

```bash
pyinstaller mouse-free.spec
# Output: dist/mouse-free.exe
```

The generated `.exe` requires no Python installation and will automatically request administrator privileges on launch.

## Usage

### Activating the grid

Press `Ctrl+Alt+Space` to open the overlay. The screen will be divided into 4 numbered quadrants.

### Navigating

Use the keys below to narrow down the target area. The mouse moves automatically to the center of the selected area at each step.

| Key | Action |
|---|---|
| `1` `2` `3` `4` | Select the corresponding quadrant (subdivides into 4) |
| `↑` | Select the top half (quadrants 1+2) |
| `↓` | Select the bottom half (quadrants 3+4) |
| `←` | Select the left half (quadrants 1+3) |
| `→` | Select the right half (quadrants 2+4) |

Number keys and arrow keys can be freely combined to reach the desired point.

### Confirming

| Key | Action |
|---|---|
| `q` | Close grid and left click |
| `e` | Close grid and right click |
| `Esc` | Close grid without clicking |

### Shortcuts without opening the grid

| Key | Action |
|---|---|
| `Ctrl+Alt+F1` | Left click at the current mouse position |
| `Ctrl+Alt+F2` | Right click at the current mouse position |
