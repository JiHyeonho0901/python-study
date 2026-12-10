def average(scores):
    total = sum(scores)
    return (total/len(scores))

result = average([80, 90, 100])
print(result)
print(average([117, 80, 203]))

#round()함수는 아주 미세한 오차 반올림해줌!

import Mytools

print(Mytools.average([1,2,3]))
print(Mytools.price_with_tax(20000))

from Mytools import average, price_with_tax

print(average([10, 20]))
print(price_with_tax(5000))

#import Mytools -> Mytools.average(...)
#import Mytools as at -> mt.average(...)
#from Mytools import average -> average(...)

#Mytools에 top3함수 만들기
import json 
from Mytools import top3

with open("score.json", "r", encoding="utf-8") as f:
    score = json.load(f)

for name, point in top3(score):
    print(name, point)