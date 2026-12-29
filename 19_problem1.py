#write a recursive function to calculate the sum of first n natural numbers.

def sum_n(n):
    return n*(n+1)//2  #// means floor division(division that returns an integer when the result is positive).

n = int(input("enter a number: "))
print(sum_n(n))