import requests
import os
from io import BytesIO
from PIL import Image
from moviepy.editor import *
import subprocess

os.environ["FFMPEG_BINARY"] = "C:/Ffmpeg/ffmpeg.exe"

save_path = "D:/MyFoLDeR/사진/이모티콘"
input_txt = "./input.txt"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/114.0.0.0 Safari/537.36"
}
headers["Referer"] = "https://gall.dcinside.com/"

isTest = input("다운로드가 필요합니까? \n테스트의 이유등으로 인해 불필요한 경우 n을 입력해주세요 > ")

open(input_txt, "w", encoding="utf-8").write("")
subprocess.run(['notepad.exe', input_txt])
inputRoot = open(input_txt, "r", encoding="utf-8").read()

title = inputRoot.split("~")[0]
urls = inputRoot.split("~")[1].split("$")

i = 1

def downloadDc(url, no):
    global i
    if os.path.exists(f"{save_path}/{title}/{no}.gif") or os.path.exists(f"{save_path}/{title}/{no}.png"):
        i += 1
        return
    content = requests.get(url, headers=headers).content
    f = Image.open(BytesIO(content)).format.lower()
    open(f"{save_path}/{title}/{no}.{f}", "wb").write(content)
    i += 1

def downloadAr(url, no):
    global i
    if os.path.exists(f"{save_path}/{title}/{no}.gif") or os.path.exists(f"{save_path}/{title}/{no}.png"):
        i += 1
        return
    headers["Referer"] = "https://arca.live/"
    content = requests.get(url, headers=headers).content
    if url.split("?")[0].split(".")[-1] == "mp4":
        if str(content).find("AccessDenied") != -1:
            print("권한 없음")
            return
        with open(f"{save_path}/{title}/temp.mp4","wb") as mp4:
            mp4.write(content)
        vfc = VideoFileClip(f"{save_path}/{title}/temp.mp4")
        vfc.speedx(vfc.fps/10).write_gif(f"{save_path}/{title}/{no}.gif")
        vfc.close()
    else:
        open(f"{save_path}/{title}/{no}.png","wb").write(content)
    i += 1

if not os.path.exists(f"{save_path}/{title}") and isTest.lower() != 'n':
    os.makedirs(f"{save_path}/{title}")

dc = True
if (urls[0].startswith("https://ac")):
    dc = False

for v in urls:
    if dc:
        downloadDc(v, i)
    else:
        downloadAr(v, i)

if os.path.exists(f"{save_path}/{title}/temp.mp4"):
    os.remove(f"{save_path}/{title}/temp.mp4")