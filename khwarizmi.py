words=100
day=0
while words < 1000:
    words *= 0.98
    words += 30
    day += 1
print("day =", day, ";", "words =", round(words, 1))



prices = [2.5, 24, 4.2, 15, 31.5, 8]

total = 0
above_10 = 0

for p in prices:
    print(p)
    total += p
    if p > 10:
        above_10 += 1

average = total/len(prices)

print("total =", total)
print("average =", round(average,1))
print("above_10 =", above_10)


