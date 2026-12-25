# write a program to find out whether a given name is present in a list or not.

names = ["bhaskar", "deba", "md"]
check = input("enter a name: ")

if(check in names):
    print("yes this name is there in list: ")

else:
    print("no this name is not there in list: ")