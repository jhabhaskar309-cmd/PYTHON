# if the languages are same of two friends,what will happen in program of problem 26.
            # ANSWER  - keys can be same but the value's can't(value's get updated)

d = {}

name = input("enter friend's name: ")
lang = input("enter language name: ")
d.update({name: lang})

name = input("enter friend's name: ")
lang = input("enter language name: ")
d.update({name: lang})

name = input("enter friend's name: ")
lang = input("enter language name: ")
d.update({name: lang})

name = input("enter friend's name: ")
lang = input("enter language name: ")
d.update({name: lang})

print(d)