import os
import sys
import threading
import keyboard
import screeninfo
import pystray
from PIL import Image
from grid import Grid
from overlay import Overlay
import mouse as mouse_ctrl


def _resource_path(filename):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, filename)

_lock = threading.Lock()
_hook = None


def get_screen_size():
    monitor = screeninfo.get_monitors()[0]
    return monitor.width, monitor.height


def create_app():
    screen_width, screen_height = get_screen_size()
    grid = Grid(screen_width, screen_height)
    overlay = Overlay(screen_width, screen_height)

    def _move_to_center():
        x, y, w, h = grid.current_area()
        mouse_ctrl.move_to(x + w // 2, y + h // 2)

    def on_key(event):
        if event.event_type == keyboard.KEY_UP:
            return True  # let key-up events through to keep modifier state in sync
        name = event.name
        if name in ('1', '2', '3', '4'):
            with _lock:
                grid.select_quadrant(int(name))
                overlay.update(grid.current_area())
                _move_to_center()
        elif name == 'q':
            _close(click='left')
        elif name == 'e':
            _close(click='right')
        elif name in ('up', 'down', 'left', 'right'):
            with _lock:
                grid.select_half(name)
                overlay.update(grid.current_area())
                _move_to_center()
        elif name == 'esc':
            _cancel()

    def activate():
        global _hook
        with _lock:
            grid.start()
            overlay.show(grid.current_area())
            _move_to_center()
        _hook = keyboard.hook(on_key, suppress=True)

    def _release_modifiers():
        for key in ('ctrl', 'alt', 'shift'):
            keyboard.release(key)

    def _close(click=None):
        global _hook
        if _hook:
            keyboard.unhook(_hook)
            _hook = None
        _release_modifiers()
        with _lock:
            grid.cancel()
            overlay.hide()
        if click == 'left':
            mouse_ctrl.left_click()
        elif click == 'right':
            mouse_ctrl.right_click()

    def _cancel():
        global _hook
        if _hook:
            keyboard.unhook(_hook)
            _hook = None
        _release_modifiers()
        with _lock:
            grid.cancel()
            overlay.hide()

    keyboard.add_hotkey('ctrl+alt+space', activate)
    keyboard.add_hotkey('ctrl+alt+f1', mouse_ctrl.left_click)
    keyboard.add_hotkey('ctrl+alt+f2', mouse_ctrl.right_click)

    def _quit(icon, item):
        icon.stop()
        overlay._schedule(overlay.root.quit)

    tray_image = Image.open(_resource_path('assets/icon.png'))
    menu = pystray.Menu(pystray.MenuItem('Quit', _quit))
    tray = pystray.Icon('Quadra', tray_image, 'Quadra: Grid Control System', menu)
    threading.Thread(target=tray.run, daemon=True).start()

    return overlay
