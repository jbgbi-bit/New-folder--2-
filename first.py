# Program No.1

'''name=input("Enter your name: ")

age=int(input("Enter your age: "))

height=float(input("Enter your height in meters: "))

Is_student=bool(input("student or not: "))

print("Student Profile___")
print("Name:__",name)
print("Age:__",age)
print("Height:__",height)
print("Student:__",Is_student)'''

# Program No.2

'''fruit= []
f = input("Enter a fruit: ")
for i in range(5):
    fruit.append(f)
    f = input("Enter a fruit: ")
print("Fruits: ",fruit)'''

# Program No.3

'''import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
 }
df = pd.DataFrame(data)
print(df)'''

# Program No.4

'''student_Name = input("Enter the number of students: ")
Roll_no = int(input("Enter the roll number: "))
Marks_Python = int(input("Enter the marks: "))
Marks_English = int(input("Enter the marks: "))
Marks_computer = int(input("Enter the marks: "))

total_marks = Marks_Python + Marks_English + Marks_computer

Average_Marks = total_marks / 3

if Average_Marks >= 80:
    result = "Excellent"
elif Average_Marks >= 60:
    result = "Good"
elif Average_Marks >= 50:
    result = "pass"
else:
    result = "You are Failed " 

print("Student Result Card")
print("Name: ",student_Name)
print("Roll No: ",Roll_no)
print("Total Marks: ",total_marks) 
print("Average Marks: ",Average_Marks)  
print("Result: ",result)   '''  
