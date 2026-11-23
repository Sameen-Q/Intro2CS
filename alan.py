age = 9
is_student = False
day = "Mon"

if age < 12: 
    print("Child ticket")
else:
    print("Adult tickrt")
if is_student:
    print("Student discount")
if day == "Sat":
    print("Weekend price")
else:
    print("Weekday price")




language = "English"

if language == "English":
    print("Hello")
elif language == "Polish":
    print("Dzien dobry")
elif language == "Spanish":
    print("Hola")
elif language == "German":
    print("Hallo")
elif language == "Chinese":
    print("你好")
else:
    print("I do not know this language yet")



word = "toy"
irregular = {
    "child" : "children",
    "mouse" : "mice",
    }
if word in irregular:
    print(irregular[word])
elif word[-1] in ("s", "x", "z"):
    print(word+"es")
elif word[-1]=="y" and word[-2] not in ("a", "e", "i", "o", "u"):
    print(word[:-1 + "ies"])
else:
    print(word + "s")








