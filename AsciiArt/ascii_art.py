from PIL import Image # type: ignore
import cv2
import _thread
import time
import playsound # type: ignore

#string samples lol
str_list = ["@","#","S","%","?","*","+",";",":",","," "]
str_list.reverse()

#전역 변수
nwidth = 185
FrameRate = 34
delay = 0

def Ascii(img_proto):
    cc = cv2.cvtColor(img_proto, cv2.COLOR_HSV2BGR)
    cc = img_proto
    img = Image.fromarray(cc)

    #resizing image
    width, height = img.size
    ratio = height / width
    new_height = int((ratio * nwidth)/2)

    img = img.resize((nwidth,new_height))

    #grayscale
    img = img.convert(mode="L")

    pixels = img.getdata()
    chars = "".join([str_list[pixel//25] for pixel in pixels])

    pixel_count = len(chars)
    ascii_image = "\n".join(chars[i:(i+nwidth)] for i in range(0, pixel_count, nwidth))
    return ascii_image

def Music():
    if delay < 0:
        time.sleep(delay*-1)
    musicPath = 'MUSIC/PATH'
    playsound.playsound(musicPath)

def Video():
    video = cv2.VideoCapture("./Samples/Badapple.mp4")
    
    _thread.start_new_thread(Music, ())

    if delay > 0:
        time.sleep(delay)
    while video.isOpened():
        success, image = video.read()
        time.sleep(1/FrameRate)
        
        print(Ascii(image))

def Save():
    video = cv2.VideoCapture("./Samples/Badapple.mp4")

    s = ""
    while video.isOpened():
        success, image = video.read()
        if success:
            s = s + Ascii(image) + "$"
        else:
            break
    open("./output.txt", "w").write(s)

def Play():
    s = open("input.txt", "r").read().split("$")
    l = len(s)

    _thread.start_new_thread(Music, ())

    if delay > 0:
        time.sleep(delay)

    for i in range(l):
        try:
            time.sleep(1/FrameRate)
            print(s[i])
        except:
            break

Play()