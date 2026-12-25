# If else and elif statements are multiway decision taken by our program due to certain conditions in our code.

# IMP. points: 1. there can be any number of eluf statements.
#              2. Last else is executed only if all the conditions inside elif fails.

# If elif else ladder

a = int(input("enter a number: "))

if(a>18):
    print("you are above the age of consent")
    print("you can drive")

elif(a<0):
    print("you are entering an invalid negative number")

elif(a==0):
    print("you are entering 0 which is not a valid age")

else:
    print("you are not above the age of consent")

print("end of the program\nthank you")    