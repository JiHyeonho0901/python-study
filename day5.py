nums=[5,2,9,1]
print(sorted(nums))
print(sorted(nums, reverse=True))

#예제
fruits = ["banana", "apple", "cherry"]
print(sorted(fruits))
print(sorted(fruits, reverse=True))

score = {"지현호": 117, "민수": 95, "영희": 203}
ranking=sorted(score.items(), key=lambda x:x[1])
print(ranking)

#evens = [n for n in nums if n % 2 == 0]
#       넣을것 for 하나씩 꺼내기 if 조건

nums=[1,2,3,4,5,6]
evens=[n for n in nums if n%2==0]
double=[n*2 for n in nums]
print(evens); print(double)

#예제
nums=[3,8,12,5,20]
cr=[n*2 for n in nums if n>10]
print(cr)

#예제 : 문장을 입력받아 가장 많이 나온 글자 3개 출력
text=input()
letters = list(text)
letters = [c for c in letters if c!= " "]

count={}
for w in letters:
    count[w]=count.get(w,0)+1
ranking= sorted(count.items(), key=lambda x:x[1], reverse=True)

for letter, n in ranking[:3]:
    print(letter,n)



text = input()                                   # ① 문장 받기: "hello world"

letters = list(text)                             # ② 글자 하나씩 리스트로
 #1:왜 새 변수를 써야해 바로 list(text)=input()이라고 쑬 수 있잖아                           #    ['h','e','l','l','o',' ','w','o','r','l','d']

letters = [c for c in letters if c != " "]       # ③ 공백 빼기 (리스트 컴프리헨션)
                 #    ['h','e','l','l','o','w','o','r','l','d']

count = {}      #2:왜 새로 {}를 만들어야돼, []이거 일수 있잖아                                 # ④ 글자 세기 (Day 4)
for w in letters:
    count[w] = count.get(w, 0) + 1
                                                 #    {'h':1, 'e':1, 'l':3, 'o':2, 'w':1, 'r':1, 'd':1}

ranking = sorted(count.items(), key=lambda x: x[1], reverse=True)
                                                 # ⑤ 많이 나온 순서로 정렬 (오늘 ②번)
                                                 #    [('l',3), ('o',2), ('h',1), ...]

for letter, n in ranking[:3]:                    # ⑥ 앞의 3개만 출력
    print(letter, n)
#3: n은 어디서 나온거야 