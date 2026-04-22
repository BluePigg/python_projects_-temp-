import pytesseract
import re
from screenshot import ScreenshotApp
from crawler import get_hanja_ddeut
import cv2
from PIL import Image
import numpy as np

def hanja_bunseok(img):
    text = pytesseract.image_to_string(img, lang='jpn+kor+eng+chi_sim+chi_tra', config=r'--oem 3 --psm 6')

    kanji_list = re.findall(r'[\u4e00-\u9fff]', text)

    if kanji_list:
        ddeut = get_hanja_ddeut(kanji_list[0])
        ddeut.append(kanji_list[0])
        return ddeut
    else:
        print("한자가 인식되지 않았습니다.")
        return ["실패", "실패", "실패"]
    
def img_to_str(img):
    text = pytesseract.image_to_string(img, lang='jpn+kor+eng+chi_sim+chi_tra', config=r'--oem 3 --psm 6')
    return text