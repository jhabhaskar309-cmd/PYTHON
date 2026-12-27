#write a program to find the sum of first n natural numbers using while loop.

n = int(input("enter a number: "))

i = 1
sum = 0          #intialise with 1 in case of product and with 0 in case of addition.
while(i<=n):
    sum += i
    i += 1

print(sum)