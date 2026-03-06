class Grid:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.stack = []

    def start(self):
        self.stack = [(0, 0, self.screen_width, self.screen_height)]

    def current_area(self):
        if self.stack:
            return self.stack[-1]
        return None

    def select_quadrant(self, quadrant):
        if not self.stack:
            return
        x, y, w, h = self.stack[-1]
        quadrants = {
            1: (x,        y,        w // 2, h // 2),
            2: (x + w//2, y,        w // 2, h // 2),
            3: (x,        y + h//2, w // 2, h // 2),
            4: (x + w//2, y + h//2, w // 2, h // 2),
        }
        if quadrant in quadrants:
            self.stack.append(quadrants[quadrant])

    def select_half(self, direction):
        if not self.stack:
            return
        x, y, w, h = self.stack[-1]
        halves = {
            'up':    (x,        y,        w,     h // 2),
            'down':  (x,        y + h//2, w,     h - h // 2),
            'left':  (x,        y,        w // 2, h),
            'right': (x + w//2, y,        w - w // 2, h),
        }
        if direction in halves:
            self.stack.append(halves[direction])

    def confirm(self):
        if not self.stack:
            return None
        x, y, w, h = self.stack[-1]
        cx = x + w // 2
        cy = y + h // 2
        self.stack = []
        return cx, cy

    def cancel(self):
        self.stack = []

    def is_active(self):
        return bool(self.stack)
