a = int(input("enter a number: "))

# If statement 1:
if(a%2 == 0):
    print("even")
# End of If statement 1:

# If statement 2:
if(a>18):
    print("you are above the age of consent")
    print("you can drive")

elif(a<0):
    print("you are entering an invalid negative number")

elif(a==0):
    print("you are entering 0 which is not a valid age")

else:
    print("you are not above the age of consent")
# End of If statement 2:

print("end of the program\nthank you")