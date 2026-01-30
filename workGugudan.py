# workGugudan.py

def get_dan():  #입력한 데이터값을 던지기 돌려주기 return
    data = int(input('단입력 >>>')) 
    return data

def display_gugudan(dan): #받은데이터=매개변수받아  출력만 for문으로 
    for k in range(1,10):
        print(f'{dan} * {k} = {dan*k}')

#함수호출 call
print('1월22일 목요일 구구단분리연습 12:17 12:41')
my = get_dan()
display_gugudan(my)
