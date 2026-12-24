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