import ai
import crawler
import screenshot
import tkinter as tk
import time
import threading
import translate

class MainApp:
    def __init__(self):
        self.shot = None
        self.root = tk.Tk()
        self.root.title("번역 해주는거")
        self.root.geometry("200x150")
        self.root.resizable(False, False)
        self.root.configure(bg="white")
        self.button = tk.Button(self.root, text="스샷", command=self.take_screenshot, bg="black", fg="white", font=("Arial", 16))
        self.button2 = tk.Button(self.root, text="확인", command=self.check, bg="green", fg="white", font=("Arial", 16))
        self.button.pack(pady=10)
        self.button2.pack(pady=10)

        self.root.mainloop()

    def screenshot(self):
        app = screenshot.ScreenshotApp()
        self.shot = app()

    def take_screenshot(self):
        threading.Thread(target=self.screenshot).start()
    
    def check(self):
        translated = translate.google_translate(ai.img_to_str(self.shot))
        print(translated)

if __name__ == "__main__":
    MainApp()