import tkinter as tk
import pyautogui
import time
import _thread

class ScreenshotApp:
    def __init__(self):
        self.root = tk.Tk()
        self.shot = None
        self.startx = None
        self.starty = None
        self.rect = None
        self.root.overrideredirect(True)
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}")
        self.root.attributes("-alpha", 0.5)
        self.root.attributes("-topmost", True)

        self.canvas = tk.Canvas(self.root, cursor="cross")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.on_mouse_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_up)

        self.root.mainloop()
    
    def on_mouse_down(self, event):
        self.startx = event.x
        self.starty = event.y
        self.rect = self.canvas.create_rectangle(self.startx, self.starty, self.startx, self.starty, outline="red", width=2)
    
    def on_mouse_drag(self, event):
        self.canvas.coords(self.rect, self.startx, self.starty, event.x, event.y)
    
    def on_mouse_up(self, event):
        endx = event.x
        endy = event.y
        self.canvas.delete(self.rect)
        self.root.destroy()
        time.sleep(0.3)

        x1 = min(self.startx, endx)
        y1 = min(self.starty, endy)
        x2 = max(self.startx, endx)
        y2 = max(self.starty, endy)
        
        screenshot = pyautogui.screenshot(region=(x1, y1, x2 - x1, y2 - y1))
        self.shot = screenshot

    def __call__(self):
        return self.shot