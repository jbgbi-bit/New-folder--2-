def Student_result(name, marks):
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)
    if average_marks >= 80:
        result = "Excellent"
    elif average_marks >= 50:
        result = "Good"
    else:
        result = "Failed"
    return result
name = input("Enter the student's name: ")
marks_python = int(input("Enter the marks for Python: "))
marks_English = int(input("Enter the marks for English: "))
marks_computer = int(input("Enter the marks for Computer: "))
total_marks = [marks_python, marks_English, marks_computer]
average_marks = sum(total_marks) / len(total_marks)
print("Student Result Card")
print("Name: ",name)
print("Python Marks: ",marks_python)
print("English Marks: ",marks_English)
print("Computer Marks: ",marks_computer)
print("Total Marks: ", sum(total_marks))
print("Average Marks: ", average_marks)
print("Result: ", Student_result(name, total_marks))
result = Student_result(name, total_marks)
