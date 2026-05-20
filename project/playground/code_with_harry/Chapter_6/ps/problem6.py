# calculate the grade of a student from his marks

marks  = int(input("please enter your marks: "))

    
if (marks > 90 and marks < 100):
    print("grade Ex")
elif (marks > 80 and marks < 90):
    print("grade A")
elif (marks > 70 and marks < 80):
    print("grade B")
elif (marks > 60 and marks < 70):
    print("grade C")
elif (marks > 50 and marks < 60):
    print("grade D")
elif (marks > 0 and marks < 50):
    print("grade F")


# 90  100 => Ex
# 80 – 90 => A
# 70 – 80 => B
# 60 – 70 => C
# 50 – 60 => D
# <50 => F