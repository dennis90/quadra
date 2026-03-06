import pyautogui
import win32gui
import win32con

pyautogui.FAILSAFE = False


def move_to(x, y):
    pyautogui.moveTo(x, y)


def _focus_window_under_cursor():
    x, y = pyautogui.position()
    hwnd = win32gui.WindowFromPoint((int(x), int(y)))
    if hwnd:
        hwnd = win32gui.GetAncestor(hwnd, win32con.GA_ROOT)
        try:
            win32gui.SetForegroundWindow(hwnd)
        except Exception:
            pass


def left_click():
    _focus_window_under_cursor()
    pyautogui.click()


def right_click():
    _focus_window_under_cursor()
    pyautogui.rightClick()
