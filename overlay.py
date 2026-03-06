import tkinter as tk
import queue


class Overlay:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self._queue = queue.Queue()
        self._visible = False

        self.root = tk.Tk()
        self.root.withdraw()
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.35)
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        self.root.configure(bg='black')

        self.canvas = tk.Canvas(
            self.root,
            width=screen_width,
            height=screen_height,
            bg='black',
            highlightthickness=0,
        )
        self.canvas.pack()
        self._poll()

    def _poll(self):
        try:
            while True:
                fn = self._queue.get_nowait()
                fn()
        except queue.Empty:
            pass
        self.root.after(10, self._poll)

    def _schedule(self, fn):
        self._queue.put(fn)

    def show(self, area):
        def _do():
            self._draw(area)
            self.root.deiconify()
            self._visible = True
        self._schedule(_do)

    def update(self, area):
        def _do():
            self._draw(area)
        self._schedule(_do)

    def hide(self):
        def _do():
            self.root.withdraw()
            self._visible = False
        self._schedule(_do)

    def _draw(self, area):
        self.canvas.delete('all')
        x, y, w, h = area

        if x > 0:
            self.canvas.create_rectangle(0, 0, x, self.screen_height, fill='black', outline='')
        if y > 0:
            self.canvas.create_rectangle(x, 0, x + w, y, fill='black', outline='')
        if x + w < self.screen_width:
            self.canvas.create_rectangle(x + w, 0, self.screen_width, self.screen_height, fill='black', outline='')
        if y + h < self.screen_height:
            self.canvas.create_rectangle(x, y + h, x + w, self.screen_height, fill='black', outline='')

        hw = w // 2
        hh = h // 2

        quadrants = {
            1: (x,      y,      x + hw, y + hh),
            2: (x + hw, y,      x + w,  y + hh),
            3: (x,      y + hh, x + hw, y + h),
            4: (x + hw, y + hh, x + w,  y + h),
        }

        colors = {1: '#1a3a5c', 2: '#1a5c3a', 3: '#5c3a1a', 4: '#5c1a3a'}

        for num, (x1, y1, x2, y2) in quadrants.items():
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=colors[num], outline='white', width=2)
            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2
            self.canvas.create_text(cx, cy, text=str(num), fill='white', font=('Arial', 48, 'bold'))

    def is_visible(self):
        return self._visible

    def mainloop(self):
        self.root.mainloop()
