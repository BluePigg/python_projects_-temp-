import pyautogui as pag
import keyboard as kb

buttonPos2 = [3500,640]

stop = False
count = 0

while not stop:
    rgb = pag.pixel(buttonPos2[0], buttonPos2[1])
    
    if kb.is_pressed('q'):
        break
    if rgb != (230, 55, 55):
        pag.click(buttonPos2[0], buttonPos2[1])
        count += 1
        pag.sleep(0.5)
    pag.sleep(0)