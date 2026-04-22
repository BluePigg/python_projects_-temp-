#모듈 불러오기
import os
import random
import shutil
import schedule
import time
from PIL import ImageChops, Image

#참조할 폴더 설정
SBC_PATH = os.path.realpath(__file__).replace("\\", "/").replace("/main.py", "")

ASSETS = os.path.realpath(f"{SBC_PATH}/assets").replace("\\", "/")
TEMP = os.path.realpath(f"{SBC_PATH}/temp").replace("\\", "/")

#이미지 비교 함수
def are_images_equal(img1, img2):
    #사이즈가 같은가
    equal_size = img1.height == img2.height and img1.width == img2.width

    #색상모드가 같고 알파값이 있는가
    if img1.mode == img2.mode == "RGBA":
        img1_alphas = [pixel[3] for pixel in img1.getdata()]
        img2_alphas = [pixel[3] for pixel in img2.getdata()]

        #알파값이 같은가
        equal_alphas = img1_alphas == img2_alphas
    else:
        equal_alphas = True

    #픽셀 단위로 비교
    equal_content = not ImageChops.difference(
        img1.convert("RGB"), img2.convert("RGB")
    ).getbbox()

    #모든 조건이 참인가
    return equal_size and equal_alphas and equal_content

#이미지 재선택 여부 함수
def have_different_image(path, images_proto):
    images = []
    for v in images_proto:
        images.append(f"{path}/{v}")

    #이미지가 1개 이하라면 재선택 필요 없음
    if images.__len__() <= 1:
        return False

    #이미지 비교를 위한 첫번째 이미지
    compare_image = images[0]

    #비교
    for image in images:
        if not are_images_equal(Image.open(image), Image.open(compare_image)):
            #다른 이미지가 있다면 재선택 필요
            return True
    
    #모든 이미지가 같다면 재선택 필요 없음
    return False


#배너 변경 함수
def main():
    #assets 내부의 유저 아이디 생성 및 반복
    for user in os.listdir(ASSETS):
        # 유저 아이디 내부의 배너 아이디 생성 및 반복
        for banner in os.listdir(f"{ASSETS}/{user}"):

            #.png 파일만 필터링
            files = os.listdir(f"{ASSETS}/{user}/{banner}")
            images = list(filter(lambda x: x.endswith(".png"),files))

            #비었으면 넣을수가 없음
            if images.__len__() == 0:
                continue

            #랜덤으로 이미지 선택
            image = random.choice(images)

            #배너 경로 지정
            bannerLocation = f"C:/Program Files (x86)/Steam/userdata/{user}/config/grid/{banner}_hero.png"

            if os.path.exists(bannerLocation) :
                #이미지가 같고 다른 이미지가 있다면 다시 선택
                while have_different_image(f"{ASSETS}/{user}/{banner}", images) and are_images_equal(Image.open(f"{ASSETS}/{user}/{banner}/{image}"), Image.open(bannerLocation)):
                    image = random.choice(images)

                #다른 이미지가 없으면 패스
                if not have_different_image(f"{ASSETS}/{user}/{banner}", images) and are_images_equal(Image.open(f"{ASSETS}/{user}/{banner}/{image}"), Image.open(bannerLocation)):
                    continue
            
            #배너 존재시 삭제
            if os.path.exists(bannerLocation):
                os.remove(bannerLocation)

            #배너 이미지를 temp에 복사
            shutil.copy(f"{ASSETS}/{user}/{banner}/{image}", TEMP)
            os.rename(f"{TEMP}/{image}", f"{TEMP}/{banner}_hero.png")

            #배너를 temp에서 grid 폴더로 이동
            shutil.move(f"{TEMP}/{banner}_hero.png", bannerLocation)

def safe_main():
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")

#main.py 실행시
# if __name__ == "__main__":

#일단 한번 실행
safe_main()

#스케줄러 설정
schedule.every(1).minutes.do(safe_main)

#대기 및 스케줄러 실행
while True:
    schedule.run_pending()
    time.sleep(1)