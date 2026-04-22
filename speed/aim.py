import pyautogui as pag
import keyboard as kb
from PIL import Image, ImageGrab

target_color = (231,60,31)

min = (655,520)
max = (1890, 1308)

clicked = []
needtoclick = []

stop = False
pixel_after_click = 200
ocha = 500
pixel = 20

while not stop:
    ss = ImageGrab.grab(bbox=(min[0],min[1],max[0],max[1]))
    pix = ss.load()

    if kb.is_pressed('q'):
        stop = True
        break
    
    for x in range(0, ss.size[0], pixel):
        for y in range(0, ss.size[1], pixel):
            if pix[x,y] == target_color:
                getout = False
                for i in clicked:
                    if abs(i[0]-x) < ocha and abs(i[1]-y) < ocha:
                        getout = True
                        break
                if getout: continue
                needtoclick.append((x,y))
                try:
                    if clicked.index((x,y,4)) or clicked.index((x,y,3)) or clicked.index((x,y,2)) or clicked.index((x,y,1)):
                        continue
                except:
                    clicked.append((x,y,5))
    for i in needtoclick:
        pag.click(i[0]+min[0],i[1]+min[1],_pause=False)
    for i in clicked:
        i = (i[0], i[1], i[2]-1)
        if i[2] <= 0:
            clicked.remove(i)
    needtoclick = []
    clicked = []

    pag.sleep(0.1)