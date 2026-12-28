#A function is a group of statements performing a specific task.
'''
syntax->    def fun1():            #this is function call.
                print('hello')

'''
'''
a = 1
b = 2
c = 3
avg = (a+b+c)/3
print(avg)
'''

#Function definition
def avg():
    a = int(input("enter a number: "))
    b = int(input("enter a number: "))
    c = int(input("enter a number: "))

    average = (a+b+c)/3
    print(average)

avg()  #Function call
avg()
avg()