# write a program to find out whether a given program is talking about bhaskar or not.

# 1st method
# post = input("enter a sentence: ")
# name = "Bhaskar"

# if(name in post):
#     print("Yes it does talk about Bhaskar")

# else:
#     print("No it does not talk about Bhaskar")


#2nd method
post = input("enter a sentence: ")

if("Bhaskar".lower() in post.lower()):
    print("Yes this post does talk about Bhaskar")

else:
    print("No this post does not talk about Bhaskar")

