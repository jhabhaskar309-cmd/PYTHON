# write a program to find whether the given username contains less than 10 characters or not.

username = input("enter a username: ")

characters = len(username)

if(characters < 10):
    print("contains less than 10 characters:")

else:
    print("does not contain less than 10 characters:")