#create a a grading system for school
# 50- 60 == A, 40-50 == B, 30-40 == C, <30 == D


user_mark = float(input(f" How much did you score \n\t Enter your mark : "))
exam_subject = str((input(" Enter your subject : ")))
if user_mark >50 : 
    print("Enter a valid mark")
else : 
    if user_mark == 50 : 
     print(f" Your grade for ", exam_subject, " is A")
    print(f"Your performance is outstanding")
if user_mark <50 : 
    print(f" Your Grade = B")
    print(f"Your performance is good")
if user_mark <= 30:
    print(f" Your Grade is C")
if user_mark < 20 : 
    print(f" Your grade is  D \n Your performance can be improved" )

