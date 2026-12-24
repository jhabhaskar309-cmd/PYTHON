# create an empty dictionary.Allow 4 friends to enter their favorite language as value and use key as their name.
#Assume that the names are unique.

# d = {}
# n = {
#     "ayush": "hindi",
#     "aaditya": "bhojpuri",
#     "bhaskar": "english",
#     "md": "urdu"
# }
# print(n)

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