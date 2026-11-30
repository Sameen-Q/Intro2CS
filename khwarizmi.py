words=100
day=0
while words < 1000:
    words *= 0.98
    words += 30
    day += 1
print(day, round(words, 1))
