def average(scores):
    return sum(scores)/len(scores)

def price_with_tax(price, rate=0.1):
    return round(price * (1+rate))


def top3(score):

    ranking= sorted(score.items(), key=lambda x:x[1], reverse=True)
    return ranking[:3]