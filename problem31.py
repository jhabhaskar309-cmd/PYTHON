# write a program t filter out spam comments.

p1 = "click this"
p2 = "buy now"
p3 = "link please"

message = input("enter your comment: ")

if((p1 in message) or (p2 in message) or (p3 in message)):
    print("this is a spam comment: ")

else:
    print("this is not a spam comment: ")