import json

score={"지현호": 117, "민수": 95, "영희": 203}

with open("score.json", "w", encoding="utf-8") as f:
    json.dump(score, f, ensure_ascii=False, indent=2)
    #w인 이유는 추가하든 새로 쓰든 짜피 전체를 다시 쓰니까 지워져도 아무것도 잃지 않는다.

with open("score.json", "r", encoding="utf-8") as f:
    loaded = json.load(f) 


print(loaded)
print(loaded["지현호"]+3)

recipes = {
    "김치찌개": {"가격": 9000, "재료": {"김치":150, "돼지고기": 80}},
    "소주": {"가격":5000, "재료": {"소주":1}}
    }

with open("recipes.json", "w", encoding="utf-8") as f:
    json.dump(recipes, f, ensure_ascii=False, indent=2)

with open("recipes.json", "r", encoding="utf-8") as f:
    r= json.load(f)

print(r["김치찌개"]["가격"])
print(r["김치찌개"]["재료"]["돼지고기"])
print(r["소주"]["가격"])
print(32*r["김치찌개"]["재료"]["돼지고기"])

#이름과 점수를 입력받타서 json에 추가하고 1~3등까지 출력하기
try:
    with open("score.json", "r", encoding="utf-8") as f:
        new=json.load(f)
except FileNotFoundError:
    new={}


name=input("이름: ")
try:
    new[name]=int(input("점수: "))

    ranking= sorted(new.items(), key=lambda x:x[1], reverse=True)
    for a, b in ranking[:3]:
        print(a,b)

    with open("score.json", "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, indent=2)
except ValueError:
    print("숫자만 넣어줘")