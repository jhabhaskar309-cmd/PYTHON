#write a program using fuctions to find greatest of three numbers.

a = int(input("enter a number: "))
b = int(input("enter a number: "))
c = int(input("enter a number: "))


def greatest(a,b,c):
    if(a>b and a>c):
        print(a)
    elif(b>a and b>c):
        print(b)
    else:
        print(c)

greatest(a,b,c)