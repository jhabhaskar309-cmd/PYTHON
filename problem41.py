#write a program to calculate the factorial of a given number using for loop.

# 5! = 1 x 2 x 3 x 4 x 5

n = int(input("enter a number: "))

fact = 1         #intialise with 1 in case of product and with 0 in case of addition.
for i in range(1, n+1):
    fact = fact*i
    print(fact)