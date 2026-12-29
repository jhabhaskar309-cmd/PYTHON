#write a python function to e=which converts inches to cm.

def inches_to_cms(inches):
    return inches * 2.54
    

inches = float(input("enter a number: "))
print(inches_to_cms(inches))
