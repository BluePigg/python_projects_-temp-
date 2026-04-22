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

URL = {"BASE":"https://gall.dcinside.com/mgallery/board/lists",
       "VIEW":"https://gall.dcinside.com/mgallery/board/view/"}

params = {'id': 'teamshanghaialice'}

raw_last = int(open("./last.txt", "r").read())

KeyboardMode = False

Reading = False
Dead = False

def Say(text):
    try:
        tts = gTTS(text=text, lang='ko')
        filename="./voice.mp3"
        tts.save(filename)
        playsound.playsound(filename)
        os.remove(filename)
    except Exception as exc:
        pass

def generate_soup(url_key,params):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}

    resp = requests.get(URL[url_key], params=params, headers=headers)
    soup = BeautifulSoup(resp.content, 'html.parser')
    return soup

def get_image(url):
    headers = {'Referer': 'https://gall.dcinside.com/','User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'}
    resp = requests.get(url=url, headers=headers)
    return resp.content

def Show_Image(images):
    if len(images) == 0:
        return
    index = 0

    # tkinter 창 생성 및 왼쪽 모니터에 배치
    root = tk.Tk()
    root.geometry("1920x1080+0+0")  # 위치: 왼쪽 모니터
    root.title("Image Viewer")
    root.configure(bg="black")  # 여백이 생기면 안 보이게 검정

    # matplotlib Figure 설정
    fig, ax = plt.subplots(figsize=(25.6, 14.4), dpi=100)
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def show_image():
        ax.clear()
        ax.imshow(images[index])
        ax.set_title(f"Image {index + 1} / {len(images)}", color="white")
        ax.axis('off')
        fig.tight_layout(pad=0)
        canvas.draw()

    def update():
        nonlocal index
        if index < len(images):
            show_image()
            index += 1
            if KeyboardMode == False:
                root.after(5000, update)
            else:
                root.bind('<space>', lambda event: update())
        else:
            root.destroy()
            root.quit()

    update()
    root.mainloop()

def Read_Post(data_no):
    new_params = params.copy()
    new_params['no'] = data_no
    new_params['page'] = '1'
    soup = generate_soup("VIEW",new_params)
    view_content_wrap = soup.find('div', {"class":"view_content_wrap"})
    title = f"{view_content_wrap.find('span', {'class':'title_headtext'}).text} {view_content_wrap.find('span', {'class':'title_subject'}).text}"
    raw_contents2 = view_content_wrap.find('div', {"class":"write_div"}).find_all('div')
    raw_contents1 = view_content_wrap.find('div', {"class":"write_div"}).find_all('p')
    raw_contents = raw_contents1 + raw_contents2
    image_list = []
    string_content = ""
    for i in raw_contents:
        img_tag = i.find('img')
        if img_tag == None:
            divs = i.find_all('div')
            for j in divs:
                string_content = f"{string_content} {j.text.strip()}"
        else:
            image_list.append(Image.open(BytesIO(get_image(img_tag.get("src")))))
    string_result = f"{title}.. {string_content}"
    
    thread = threading.Thread(target=Say, args=(string_result,))
    thread.start()
    Show_Image(image_list)
    thread.join()

last = raw_last
page = 1
wait_time = 0


def OnOffGui():
    root = tk.Tk()
    root.geometry("300x200")
    root.title("DC 글 읽어주는거")

    def toggle(button):
        global Reading
        if not Reading:
            Reading = True
            button.config(text="켜짐", bg="green")
        else:
            Reading = False
            button.config(text="꺼짐", bg="red")
    def keyboard_toggle(button):
        global KeyboardMode
        if not KeyboardMode:
            KeyboardMode = True
            button.config(text="key", bg="green")
        else:
            KeyboardMode = False
            button.config(text="auto", bg="red")
    def UpdateToRecent():
        global last
        try:
            soup = generate_soup("BASE", params)
            all_trs = soup.find('tbody').find_all('tr')
            trs = [
                tr for tr in all_trs
                if (tr.get('data-no') is not None) and tr and (tr.find('td', {'class':'gall_subject'}).text != "공지")
            ]
            trs.sort(key=lambda x: int(x.get('data-no')), reverse=True)
            last = int(trs[0].get('data-no'))-1
            LastLabel.config(text=last+1)
            new_params = params.copy()
            new_params['no'] = last+1
            new_params['page'] = '1'
            soup = generate_soup("VIEW",new_params)
            view_content_wrap = soup.find('div', {"class":"view_content_wrap"})
            title = f"{view_content_wrap.find('span', {'class':'title_headtext'}).text} {view_content_wrap.find('span', {'class':'title_subject'}).text}"
            TitleLabel.config(text=title)
            open("./last.txt", "w").write(f"{last}")
        except:
            pass

    button = tk.Button(
        root,
        text="꺼짐",
        width=10,
        height=2,
        bg="red",
        fg="white"
    )
    button.config(command=lambda: toggle(button))
    button.pack(pady=5)
    keyboardButton = tk.Button(
        root,
        text="auto",
        width=4,
        height=1,
        border=1,
        bg="red",
        relief="solid",
    )
    keyboardButton.pack(padx=5)
    keyboardButton.config(command=lambda: keyboard_toggle(keyboardButton))
    Frame = tk.Frame(root, width=300, height=50, bg="white")
    Frame.pack(pady=5)
    LastLabel = tk.Label(
        Frame,
        text=last,
        font=("Arial", 12),
        bg="white",
        border=1,
        relief="solid",
    )
    LastLabel.grid(row=0, column=1, padx=5)
    TitleLabel = tk.Label(
        root,
        text="현재 글 제목",
        bg="white",
        relief="solid",
        width=20
    )
    TitleLabel.pack(pady=5)
    UpdateButton = tk.Button(
        root,
        text="최신 글로",
        width=10,
        height=2,
        bg="white",
        border=1,
        relief="solid",
        command=lambda: UpdateToRecent()
    )
    UpdateButton.pack(pady=5)
    def LeftButtonClick():
        global last
        last -= 1
        LastLabel.config(text=last+1)
        new_params = params.copy()
        new_params['no'] = last+1
        new_params['page'] = '1'
        soup = generate_soup("VIEW",new_params)
        view_content_wrap = soup.find('div', {"class":"view_content_wrap"})
        title = f"{view_content_wrap.find('span', {'class':'title_headtext'}).text} {view_content_wrap.find('span', {'class':'title_subject'}).text}"
        TitleLabel.config(text=title)
        open("./last.txt", "w").write(f"{last}")
    def RightButtonClick():
        global last
        last += 1
        LastLabel.config(text=last+1)
        new_params = params.copy()
        new_params['no'] = last+1
        new_params['page'] = '1'
        soup = generate_soup("VIEW",new_params)
        view_content_wrap = soup.find('div', {"class":"view_content_wrap"})
        title = f"{view_content_wrap.find('span', {'class':'title_headtext'}).text} {view_content_wrap.find('span', {'class':'title_subject'}).text}"
        TitleLabel.config(text=title)
        open("./last.txt", "w").write(f"{last}")
    def EntryButtonClick():
        global last
        try:
            last = int(Entry.get())+1
            LastLabel.config(text=last+1)
            new_params = params.copy()
            new_params['no'] = last+1
            new_params['page'] = '1'
            soup = generate_soup("VIEW",new_params)
            view_content_wrap = soup.find('div', {"class":"view_content_wrap"})
            title = f"{view_content_wrap.find('span', {'class':'title_headtext'}).text} {view_content_wrap.find('span', {'class':'title_subject'}).text}"
            TitleLabel.config(text=title)
            open("./last.txt", "w").write(f"{last}")
        except:
            pass

    LeftButton = tk.Button(
        Frame,
        text="<",
        width=2,
        height=1,
        border=1,
        bg="white",
        relief="solid",
        
    )
    LeftButton.grid(row=0, column=0, padx=5)
    RightButton = tk.Button(
        Frame,
        text=">",
        width=2,
        height=1,
        border=1,
        bg="white",
        relief="solid",
        
    )
    Entry = tk.Entry(
        Frame,
        width=15,
        font=("Arial", 12),
        bg="white",
        border=1,
        relief="solid",
    )
    Entry.grid(row=1, column=1, pady=5)
    EntryButton = tk.Button(
        Frame,
        text="확인",
        width=2,
        height=1,
        border=1,
        bg="green",
        relief="solid",
    )
    EntryButton.grid(row=1, column=2, padx=5)
    RightButton.grid(row=0, column=2, padx=5)
    LeftButton.config(command=LeftButtonClick)
    RightButton.config(command=RightButtonClick)
    EntryButton.config(command=EntryButtonClick)

    def Kill():
        global Dead
        Dead = True
        root.destroy()
    root.protocol("WM_DELETE_WINDOW", Kill)

    root.mainloop()

threading.Thread(target=OnOffGui).start()

while True:
    try:
        if Dead == True:
            break
        if Reading == False:
            time.sleep(0.1)
            continue
        new_params = params.copy()
        new_params['page'] = f"{page}"
        soup = generate_soup("BASE", new_params)
        time.sleep(wait_time)
        all_trs = soup.find('tbody').find_all('tr')
        trs = [
            tr for tr in all_trs
            if (tr.get('data-no') is not None) and tr and (tr.find('td', {'class':'gall_subject'}).text != "공지")
        ]
        
        cur = last
        biggest = 0
        readed = True
        locked = False
        
        for i in trs:
            data_no = int(i.get('data-no'))
            
            if data_no > last:
                readed = False
                if data_no < biggest or biggest == 0:
                    biggest = data_no
            if (data_no == last) or (data_no == last + 1):
                cur = biggest
                if data_no == last + 1:
                    cur = data_no
                open("./last.txt", "w").write(f"{cur}")
                last = cur
                Read_Post(f"{cur}")
                readed = True
                locked = True
                page = 1
        if readed == False & locked == False:
            page += 1
            continue
        print("5초 대기")
        print(last)

        wait_time = 0
        time.sleep(5)
    except Exception as exception:
        wait_time += 0.1
        continue