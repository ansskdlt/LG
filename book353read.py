# book353read.py
# 353page hello.txt파일에서 데이터 읽기 
path = 'hello.txt' 

file = open(path, 'r', encoding='UTF-8') 
s = file.read()
print(s) #파일내용 읽어와서 출력 
file.close()
print('hello.txt 파일열기 성공했습니다  4시 28분 ')

