#  Write a program to find out whether a student has passed or failed if it requires a total of
# 40% and at least 33% in each subject to pass. Assume 3 subjects and take marks as an
# input from the user.
name = input("please enter name: ")
sub1 = float(input("please enter marks for science: "))
sub2 = float(input("please enter marks for english: "))
sub3 = float(input("please enter marks for maths: "))

total = (100*(sub1 + sub2 + sub3))/300

if (total >= 40 and sub1 >=33 and sub2 >=33 and sub3 >=33):
    print("PASSED ", total)
else:
    print("FAILED ", total)