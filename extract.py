from urllib.request import urlopen
from urllib.parse import quote
import os, zipfile, threading
import tkinter as tk
import ctypes
need = [["mini.zip", True, 1], ["音乐.zip", True, 27], ["Camera.zip", False, 71], ["装电脑.zip", True, 113], ["PhotoShop.zip", True, 148]]
finished = 0
def get(url):
    while True:
        try:
            response = urlopen(url)
            data = response.read()
            response.close()
            return data
        except:
            ctypes.windll.user32.MessageBoxW(0, "等网络好了，再按确定", "", 0)
def init():
    global canvas, con, conText, counts, root
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
    root = tk.Tk()
    canvas = tk.Canvas(root, width = 2450, height = 1150, bg = "#000")
    canvas.pack()
    x = 0; y = 0
    con = []
    counts = sum(i[2] for i in need)
    for i in range(len(need)):
        con.append([])
        canvas.create_text(330, 40 + y * 45, text = need[i][0], \
            font = ("Consolas", 10, "bold"), fill = "#FFF", anchor = "e")
        for j in range(need[i][2]):
            block = canvas.create_rectangle(350 + x * 90, 20 + y * 45, \
                430 + x * 90, 60 + y * 45, width = 0)
            canvas.create_text(390 + x * 90, 40 + y * 45, \
                text = f"{j + 1:03d}", \
                font = ("Consolas", 8, "bold"), fill = "#000")
            x += 1
            if x == 23:
                y += 1
                x = 0
            con[i].append([block, 0])
        if x != 0:
            y += 1
            x = 0
        y += 0.5
    conText = canvas.create_text(600, 1080, text = "", \
                font = ("Consolas", 25, "bold"), fill = "#FF0")
    canvas.create_rectangle(1200, 1035, 1500, 1135, width = 0, fill = "#CCC")
    canvas.create_rectangle(1600, 1035, 1900, 1135, width = 0, fill = "#F00")
    canvas.create_rectangle(2000, 1035, 2300, 1135, width = 0, fill = "#0F0")
    canvas.create_text(1350, 1080, text = "待下载", font = ("黑体", 15), fill = "#000")
    canvas.create_text(1750, 1080, text = "下载中", font = ("黑体", 15), fill = "#000")
    canvas.create_text(2150, 1080, text = "已下载", font = ("黑体", 15), fill = "#000")
def extract(nameID, ex, files):
    head = "https://raw.githubusercontent.com/jang-jeol-dong/jang-jeol-dong/refs/heads/main/"
    z = open("temp.bin" if ex else "Extracted/" + need[nameID][0], "wb")
    for i in range(files):
        global finished, con
        con[nameID][i][1] = 1
        url = f"{head}{quote(need[nameID][0])}.{i + 1:03d}"
        z.write(get(url))
        finished += 1
        con[nameID][i][1] = 2
    z.close()
    if ex:
        zf = zipfile.ZipFile("temp.bin", "r")
        zf.extractall("Extracted")
        zf.close()
        os.remove("temp.bin")
def work():
    os.mkdir("Extracted")
    for i in range(len(need)):
        extract(i, need[i][1], need[i][2])
    ctypes.windll.user32.MessageBoxW(0, "files in folder is 'Extracted'.", "Finished!", 0)
    exit()
def tick():
    global root
    canvas.itemconfig(conText, text = f"Finished: {finished:03d} / {counts:03d}")
    for i in con:
        for j in i:
            canvas.itemconfig(j[0], fill = ["#CCC", "#F00", "#0F0"][j[1]])
    root.after(100, tick) # 100ms, 10Hz
def setup():
    percent = ctypes.windll.user32.MessageBoxW(0, "检查设置 → 系统 → 缩放 是否为300%？", "", 36)
    if percent == 6:
        threading.Thread(target = work).start()
        tick()
    else:
        ctypes.windll.user32.MessageBoxW(0, "设置 → 系统 → 缩放 调成300%后重试", "", 0)
        exit()
init(), setup()
