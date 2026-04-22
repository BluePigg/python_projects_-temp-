import ai
import crawler
import screenshot
import tkinter as tk
import time
import threading

class MainApp:
    def __init__(self):
        self.shot = None
        self.root = tk.Tk()
        self.root.title("한자 알려주는거")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        self.root.configure(bg="white")
        self.label = tk.Label(self.root, text="?", bg="white", font=("Arial", 16))
        self.mean = tk.Label(self.root, text="뜻", bg="white", font=("Arial", 16))
        self.sound = tk.Label(self.root, text="소리", bg="white", font=("Arial", 16))
        self.button = tk.Button(self.root, text="스샷", command=self.take_screenshot, bg="black", fg="white", font=("Arial", 16))
        self.button2 = tk.Button(self.root, text="확인", command=self.check, bg="green", fg="white", font=("Arial", 16))
        self.label.pack(pady=10)
        self.mean.pack(pady=10)
        self.sound.pack(pady=10)
        self.button.pack(pady=10)
        self.button2.pack(pady=10)

        self.root.mainloop()

    def screenshot(self):
        app = screenshot.ScreenshotApp()
        self.shot = app()

    def take_screenshot(self):
        threading.Thread(target=self.screenshot).start()
        # time.sleep(0.5)
        # self.check()
    
    def check(self):
        hanja = ai.hanja_bunseok(self.shot)
        self.label.config(text=hanja[2])
        self.mean.config(text=hanja[0])
        self.sound.config(text=hanja[1])

if __name__ == "__main__":
    MainApp()