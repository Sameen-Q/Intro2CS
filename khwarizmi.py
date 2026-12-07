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






words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
irregulars = {"child": "children", "mouse": "mice"}
plurals = []

# plural machine
for word in words:
  if word in irregulars:
    plural = irregulars[word]
  elif word[-1] in ("s", "x", "z") or word[-2:] in ("ch", "sh"):
    plural = word + "es"
  elif word[-1] == "y" and word[-2] not in "aeiou":
    plural = word[:-1] + "ies"
  else:
    plural = word + "s"

  plurals.append(plural)


# Count vowels
  vowel_count = 0
  for letter in plural:
    if letter in "aeiou":
      vowel_count += 1

  print(f"{word} -> {plural} (vowels: {vowel_count})")


# Add plural lengths
total = 0
index = 0
while total < 30:
  total += len(plurals[index])
  index += 1

print("---")
print("Plurals list:", plurals)
print("Total length:", total)
print("Plurals needed to reach 30:", index)


