# Attempt problem 36 with while loop.
#write a program to print multiplication table of a given number using while loop.

n = int(input("enter a number: "))
i = 1

while(i in range(1, 11)):       #while(i<11):
    print(f"{i}x{n} = {i*n}")
    i += 1
