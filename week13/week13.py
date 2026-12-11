
# def lettertable(text):
#     alphabet="abcdefghijklmnopqrstuvwxyz"
#     count={}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch]+=1
#             else:
#                 count[ch]=1
#     for letter in sorted(count):
#         print(letter, count[letter])
# sentence=input("enter a sentence:")
# lettertable(sentence)

# def letterw(text):
#     text=text.lower()
#     for letter in "abcdefghıijklmnopqrstuvwxyz":
#         n=text.count(letter)
#         if n>0:
#             print(letter,n)
# letterw("hellomyjjjj")

# def add_fruits(inventory,fruit,guantity=0):
#     if fruit in inventory:
#         inventory[fruit]+=guantity
#     else:
#         inventory[fruit]=guantity
# newinventory={}
# add_fruits(newinventory,"apple",10)
# print("apple"in newinventory)
# print(newinventory)
# add_fruits(newinventory,"apple",guantity=5)
# print("apple"in newinventory)
# print(newinventory)
# add_fruits(newinventory,"banana")
# print(newinventory)
# for key,value in newinventory.items():
#     print(key,value)

# def translator(semtence):
#     pirate={"sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"watey","madam":"proud beauty","professor":"foul blaggart","hello":"avast","students":"swabbies"}
#     result=[]
#     for word in semtence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translator("hello there students"))
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# def average(scores):
#     total=0
#     for score in scores:
#         total+=score
#     return total/len(scores)
# def getgrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark>=80:
#         return "B"
#     elif mark>=70:
#         return "C"
#     elif mark>=60:
#         return "D"
#     else:
#         return "F"
# def reportgrades(grades):
#     for name in grades:
#         avg=average(grades[name])
#         print(name,round(avg,1),getgrade(avg))
# def topsctudents(scores):
#     best=None
#     for name in scores:
#         if best is None or average(scores[name]) > average(scores[best]):
#             best=name
#     return best
#
# reportgrades(grades)
# print(topsctudents(grades))


