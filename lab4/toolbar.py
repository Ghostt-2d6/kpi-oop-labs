import tkinter as tk


class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip_window = None
        self.widget.bind("<Enter>", self.on_enter)
        self.widget.bind("<Leave>", self.on_leave)
        self.widget.bind("<ButtonPress>", self.on_leave)

    def on_enter(self, event=None):
        if self.tip_window is not None or not self.text:
            return
        x = self.widget.winfo_rootx() + 12
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip_window = tk.Toplevel(self.widget)
        self.tip_window.wm_overrideredirect(True)
        self.tip_window.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            self.tip_window, text=self.text, background="#FFFFE0",
            foreground="#000000", relief=tk.SOLID, borderwidth=1,
            font=("Segoe UI", 9), padx=6, pady=2
        )
        label.pack()

    def on_leave(self, event=None):
        if self.tip_window is not None:
            self.tip_window.destroy()
            self.tip_window = None


class IconDrawer:
    """Динамічно створює растрові іконки tk.PhotoImage без зовнішніх файлів."""

    def __init__(self, master, width=20, height=20):
        self.master = master
        self.width = width
        self.height = height

    def _new_image(self):
        return tk.PhotoImage(master=self.master, width=self.width, height=self.height)

    def _put_pixel(self, img, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            img.put(color, (x, y))

    def _draw_line(self, img, x0, y0, x1, y1, color, thickness=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        x, y = x0, y0
        while True:
            for ox in range(thickness):
                for oy in range(thickness):
                    self._put_pixel(img, x + ox, y + oy, color)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def _draw_rect(self, img, x1, y1, x2, y2, outline, fill=None):
        if fill is not None:
            for y in range(y1 + 1, y2):
                for x in range(x1 + 1, x2):
                    self._put_pixel(img, x, y, fill)
        for x in range(x1, x2 + 1):
            self._put_pixel(img, x, y1, outline)
            self._put_pixel(img, x, y2, outline)
        for y in range(y1, y2 + 1):
            self._put_pixel(img, x1, y, outline)
            self._put_pixel(img, x2, y, outline)

    def _draw_ellipse(self, img, x1, y1, x2, y2, outline, fill=None):
        cx = (x1 + x2) / 2.0
        cy = (y1 + y2) / 2.0
        rx = (x2 - x1) / 2.0
        ry = (y2 - y1) / 2.0
        if rx <= 0 or ry <= 0:
            return
        inner_rx = max(rx - 1.2, 0.0)
        inner_ry = max(ry - 1.2, 0.0)
        for y in range(int(y1) - 1, int(y2) + 2):
            for x in range(int(x1) - 1, int(x2) + 2):
                nx = (x - cx) / rx
                ny = (y - cy) / ry
                outer_val = nx * nx + ny * ny
                if outer_val <= 1.05:
                    if inner_rx > 0 and inner_ry > 0:
                        inx = (x - cx) / inner_rx
                        iny = (y - cy) / inner_ry
                        is_inner = (inx * inx + iny * iny) < 1.0
                    else:
                        is_inner = False
                    if not is_inner:
                        self._put_pixel(img, x, y, outline)
                    elif fill is not None:
                        self._put_pixel(img, x, y, fill)

    def create_point_icon(self):
        img = self._new_image()
        self._draw_ellipse(img, 7, 7, 13, 13, outline="#000000", fill="#000000")
        return img

    def create_line_icon(self):
        img = self._new_image()
        self._draw_line(img, 3, 15, 15, 3, "#000000", thickness=2)
        return img

    def create_rect_icon(self):
        img = self._new_image()
        self._draw_rect(img, 2, 4, 17, 15, outline="#000000")
        return img

    def create_ellipse_icon(self):
        img = self._new_image()
        self._draw_ellipse(img, 2, 4, 17, 15, outline="#000000", fill="#87CEEB")
        return img

    def create_line_oo_icon(self):
        img = self._new_image()
        self._draw_line(img, 4, 15, 15, 4, "#1E3A8A", thickness=1)
        self._draw_ellipse(img, 1, 12, 7, 18, outline="#1E3A8A", fill="#FFD166")
        self._draw_ellipse(img, 12, 1, 18, 7, outline="#1E3A8A", fill="#FFD166")
        return img

    def create_cube_icon(self):
        img = self._new_image()
        edge_color = "#2E5B88"
        self._draw_rect(img, 2, 7, 12, 17, outline=edge_color)
        self._draw_rect(img, 7, 2, 17, 12, outline=edge_color)
        self._draw_line(img, 2, 7, 7, 2, edge_color)
        self._draw_line(img, 12, 7, 17, 2, edge_color)
        self._draw_line(img, 12, 17, 17, 12, edge_color)
        self._draw_line(img, 2, 17, 7, 12, edge_color)
        return img

    def create_clear_icon(self):
        img = self._new_image()
        self._draw_line(img, 4, 4, 14, 14, "#C0392B", thickness=2)
        self._draw_line(img, 14, 4, 4, 14, "#C0392B", thickness=2)
        return img


class Toolbar(tk.Frame):
    ID_POINT = 101
    ID_LINE = 102
    ID_RECT = 103
    ID_ELLIPSE = 104
    ID_LINE_OO = 105
    ID_CUBE = 106
    ID_CLEAR = 107
    TTN_NEEDTEXT = 1
    BN_CLICKED = 0

    def __init__(self, master, command_callback):
        super().__init__(master, bd=1, relief=tk.RAISED, bg="#F0F0F0")
        self.command_callback = command_callback
        self.buttons = {}
        self.tooltips = {}
        self.icons = {}
        self.active_id = None
        self.icon_drawer = IconDrawer(self)
        self._create_buttons()

    def _create_buttons(self):
        shape_items = [
            (self.ID_POINT, "Крапка", "Крапка", self.icon_drawer.create_point_icon),
            (self.ID_LINE, "Лінія", "Лінія", self.icon_drawer.create_line_icon),
            (self.ID_RECT, "Прямокутник", "Прямокутник", self.icon_drawer.create_rect_icon),
            (self.ID_ELLIPSE, "Еліпс", "Еліпс", self.icon_drawer.create_ellipse_icon),
            (self.ID_LINE_OO, "Лінія з кружечками", "Лінія з кружечками", self.icon_drawer.create_line_oo_icon),
            (self.ID_CUBE, "Каркас куба", "Каркас куба", self.icon_drawer.create_cube_icon)
        ]
        for tool_id, label_text, tip_text, icon_builder in shape_items:
            icon = icon_builder()
            self.icons[tool_id] = icon
            btn = tk.Button(
                self, image=icon, text=f" {label_text}", compound=tk.LEFT,
                relief=tk.FLAT, bg="#F0F0F0", activebackground="#D0E4F5",
                padx=8, pady=4, font=("Segoe UI", 9),
                command=lambda tid=tool_id: self.on_notify(tid, self.BN_CLICKED)
            )
            btn.pack(side=tk.LEFT, padx=2, pady=2)
            self.buttons[tool_id] = btn
            self.tooltips[tool_id] = ToolTip(btn, tip_text)

        separator = tk.Frame(self, width=2, bd=1, relief=tk.SUNKEN, bg="#CCCCCC")
        separator.pack(side=tk.LEFT, fill=tk.Y, padx=6, pady=4)

        clear_icon = self.icon_drawer.create_clear_icon()
        self.icons[self.ID_CLEAR] = clear_icon
        clear_btn = tk.Button(
            self, image=clear_icon, text=" Очистити", compound=tk.LEFT,
            relief=tk.FLAT, bg="#F0F0F0", activebackground="#F5D0D0",
            padx=8, pady=4, font=("Segoe UI", 9),
            command=lambda: self.on_notify(self.ID_CLEAR, self.BN_CLICKED)
        )
        clear_btn.pack(side=tk.LEFT, padx=2, pady=2)
        self.tooltips[self.ID_CLEAR] = ToolTip(clear_btn, "Очистити полотно")

    def on_notify(self, control_id, code):
        if code == self.TTN_NEEDTEXT:
            tip = self.tooltips.get(control_id)
            return tip.text if tip is not None else ""
        if code == self.BN_CLICKED:
            if control_id in self.buttons:
                self.set_active_button(control_id)
            if self.command_callback is not None:
                self.command_callback(control_id)
        return None

    def set_active_button(self, control_id):
        self.active_id = control_id
        for tid, btn in self.buttons.items():
            if tid == control_id:
                btn.config(relief=tk.SUNKEN, bg="#CCE4F7")
            else:
                btn.config(relief=tk.FLAT, bg="#F0F0F0")