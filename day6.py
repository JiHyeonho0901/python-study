with open("memo.txt", "w", encoding="UTF-8") as f:
    f.write("안녕 파이썬\n")
    f.write("day 6  시작\n")

with open("memo.txt", "a", encoding="UTF-8") as f:
    f.write("새로 쓴 내용\n")

with open("memo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

score = {"지현호":117, "민수":95, "영희":203}

with open("score.txt", "w", encoding="utf-8") as f:
    for name, point in score.items():
        f.write(f"{name},{point}\n")


#with open("score.txt", "r", encoding="utf-8") as f:
 #   for line in f:
  #      name, point = line.strip().split(",")
   #     print(name, point, type(point))
  #      print(point + p)

# loaded = {}
# with open("score.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         name, point = line.strip().split(",")
#         loaded[name]=int(point)
# print(loaded)

#n=int(input("숫자 입력: "))
#print(100/n)

# try:
#     n=int(input("숫자 입력: "))
#     print(100/n)
# except ValueError:
#     print("숫자만 입력하시오")
# except ZeroDivisionError:
#     print("0으로 못나눠")

# try:
#     with open("없는 파일.txt", "r", encoding="utf-8") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("파일이 없음")

#예제(score에 점수 추가하고 3등까지 나열)

with open("score.txt", "a", encoding="utf-8") as f:
    name=input("이름: ")
    point=input("점수: ")


    try:
        point=int(point)#방금 입력받은 점수를 정수처리

        with open("score.txt", "a", encoding="utf-8") as f:
            f.write(f"{name},{point}\n")#f라이트를 써야 저장
        
        count={}
        with open("score.txt", "r", encoding="utf-8") as f:
            for line in f:
                n,p=line.strip().split(",")
                count[n]=int(p) #여기서 기존 점수를 정수처리, 이거 하나 하려고 파일 읽은거

    
        ranking= sorted(count.items(), key=lambda x:x[1], reverse=True)
        for a, b in ranking[:3]:
            print(a,b)

    except ValueError:
        print("숫자만 넣어줘")
    






