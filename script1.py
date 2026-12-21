import tkinter as tk
import random
import math
import time
import sys

# 这里可以自己改文字
tips = ["胡宇涵", "莲塘一中", "江财", "09", "01", "04", "666"]
colors = ["pink", "lightblue", "lightgreen", "lemonchiffon", "plum"]

def heart_points(n, sw, sh):
    pts = []
    for i in range(n):
        t = i / n * 2 * math.pi
        x = 16 * (math.sin(t) ** 3)
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        sx = int(sw / 2 + x * 22)
        sy = int(sh / 2 - y * 22)
        pts.append((max(0, sx), max(0, sy)))
    return pts

def create_popup(x, y, text):
    win = tk.Toplevel()
    win.geometry(f"150x60+{x}+{y}")
    win.attributes('-topmost', 1)
    bg = random.choice(colors)
    tk.Label(win, text=text, bg=bg, font=("微软雅黑",13)).pack(expand=True)
    return win

def main():
    root = tk.Tk()
    root.withdraw()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    hearts = []
    points = heart_points(70, sw, sh)
    for i,(x,y) in enumerate(points):
        word = tips[0] if i==0 else random.choice(tips)
        w = create_popup(x,y,word)
        hearts.append(w)
        root.update()
        time.sleep(0.06)
    root.mainloop()

if __name__ == "__main__":
    main()
