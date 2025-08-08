# Task 1: Create a Dictionary of Student Marks

marks = {'Alice':'85','Suraj':'80','Aakash':'90'}
inpt = input("Enter the student's name: ")
if inpt in marks:
    print(inpt+"'s marks:",marks.get(inpt))
else:
    print('Student not found')