# write a program to calculate the grade of a student from his marks.

marks = int(input("enter your marks: "))

if(marks>=90):
    print("grade: Excellent")

elif(marks>=80):
    print("grade: A")

elif(marks>=70):
    print("grade: B")

elif(marks>=60):
    print("grade: C")

elif(marks>=50):
    print("grade: D")

else:
    print("fail")