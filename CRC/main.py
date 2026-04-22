polynomial = 0b100000111 # x^8 + x^2 + x + 1 (약속한 다항식)

def Generate_CRC(data): #오류 검출 코드 생성 함수
    crc = data << (polynomial.bit_length()-1) #다항식만큼 자릿수 생성
    bits = crc.bit_length()-1
    t_polynomial = polynomial << (bits-(polynomial.bit_length()-1)) # 맨 왼쪽으로 밀기

    for i in range(data.bit_length()): #한칸씩 밀면서 앞자리와 맞는 비트가 1이면 XOR 연산
        if (crc >> (bits-i)) & 1:
            crc ^= (t_polynomial >> i)

    return crc #연산후 나머지 반환

def Check(data): #오류 검출 검사 함수
    crc = data #연산을 위해 데이터 복사
    bits = crc.bit_length()
    t_polynomial = polynomial << (bits-polynomial.bit_length()) # 맨 왼쪽으로 밀기

    for i in range(bits - polynomial.bit_length() + 1): #상술한것과 같은 연산
        if (crc >> (bits-i-1)) & 1:
            crc ^= (t_polynomial >> i)
    
    return crc==0 #나머지가 0인가

data = 0b110000111000101100011 #전달할 데이터 (abc)

crc = Generate_CRC(data) # 오류 검출코드 (CRC) 생성
res = (data << (polynomial.bit_length()-1)) | crc # 전송 데이터에 CRC 붙히기
print(f"(오염 없음) 전달받은 데이터: {bin(res)}, 무결성 여부: {Check(res)}") #오염 없는 데이터 검사
res += 1 # 데이터 오염 구사
for i in range(255):
    res += 1
    if (Check(res) == True):
        print("ㅋ")

print(f"(오염 이후) 전달받은 데이터: {bin(res)}, 무결성 여부: {Check(res)}") #오염 된 데이터 검사



