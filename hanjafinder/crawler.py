from gtts import gTTS
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from PIL import Image
from io import BytesIO
import threading
import time
import requests
import playsound
import os

URL = {"BASE":"https://dic.daum.net/search.do",
       "VIEW":"https://hanja.dict.naver.com/#/entry/ccko/"}

params = {'dic':"hj"}

def generate_soup(url_key,params):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}

    resp = requests.get(URL[url_key], params=params, headers=headers)
    soup = BeautifulSoup(resp.content, 'html.parser')
    return soup

def get_hanja_ddeut(hanja):
    params = {'q': hanja}
    soup = generate_soup("BASE",params)
    res = soup.find("div", attrs={"name": "searchHanjas"}).find("a", class_="sub_read").text.split(",")[0]
    return res.split(" ")

if __name__ == "__main__":
    print(get_hanja_ddeut('必'))