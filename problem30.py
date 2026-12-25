# write a program to find out wheteher a student is passed or failed if it requires a total of 40% and at least
# 33% in each subject to pass.Assume 3 subjects and take marks as an input from the user.

marks_subject1 = int(input("enter marks of subject 1:"))
marks_subject2 = int(input("enter marks of subject 2:"))
marks_subject3 = int(input("enter marks of subject 3:"))

total_percentage = (100*(marks_subject1 + marks_subject2 + marks_subject3))/300

if(total_percentage >= 40 and marks_subject1 >= 33 and marks_subject2 >= 33 and marks_subject3 >= 33):
    print("you are pass: ", total_percentage)

else:
    print("you are fail: ", total_percentage)