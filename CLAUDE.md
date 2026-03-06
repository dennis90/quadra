# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup & Running

```bash
python -m venv .venv
.venv\Scripts\activate        # cmd
.venv\Scripts\Activate.ps1    # PowerShell

pip install -r requirements.txt

# Must run as Administrator (required for global hotkeys)
python main.py
```

## Architecture

The app runs a persistent tkinter window (hidden by default) in the main thread, while `keyboard` hooks fire callbacks from a background thread. Communication between threads goes through a `queue.Queue` polled via `root.after(10, ...)` in `overlay.py`.

**Flow:**
1. `main.py` calls `create_app()` then `overlay.mainloop()` — the tkinter main loop runs on the main thread
2. `app.py` registers `Ctrl+Alt+Space` as the activation hotkey
3. On activation, `keyboard.hook(on_key, suppress=True)` captures all subsequent keypresses exclusively until the grid is closed
4. Key events are handled in `on_key`; UI updates are scheduled via `overlay._schedule()` (thread-safe queue)
5. On close (`Esc`, `q`, `e`), the hook is unhooked and `keyboard.release()` is called for modifier keys to prevent stuck-key state

**Critical threading rule:** Never call tkinter methods directly from keyboard callbacks — always use `overlay._schedule(fn)` to queue the call for the main thread.

## Hotkeys

| Key | Action |
|---|---|
| `Ctrl+Alt+Space` | Activate grid |
| `1` / `2` / `3` / `4` | Select quadrant (subdivides into 4) |
| `↑` `↓` `←` `→` | Select half (subdivides into 2) |
| `q` | Close grid + left click |
| `e` | Close grid + right click |
| `Esc` | Close grid without clicking |
| `Ctrl+Alt+F1` | Left click (without opening grid) |
| `Ctrl+Alt+F2` | Right click (without opening grid) |

## Key Implementation Notes

- `keyboard` event names: use `'esc'` (not `'escape'`), `'up'`/`'down'`/`'left'`/`'right'` for arrows
- `suppress=True` in `keyboard.hook` blocks events from reaching other apps; return `True` from the hook callback for key-up events so modifier key state is tracked correctly by the library
- `overlay.py` creates the tkinter `root` at startup (withdrawn), never destroys and recreates it — use `deiconify`/`withdraw` to show/hide
