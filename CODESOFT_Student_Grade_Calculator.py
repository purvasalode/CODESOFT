# Student Grade Calculator

num_subjects = int(input("Enter the number of subjects: "))

total_marks = 0

for i in range(1, num_subjects + 1):
    marks = float(input(f"Enter marks for Subject {i} (out of 100): "))
    total_marks += marks

average_percentage = total_marks / num_subjects

# Grade Calculation
if average_percentage >= 90:
    grade = "A+"
elif average_percentage >= 80:
    grade = "A"
elif average_percentage >= 70:
    grade = "B"
elif average_percentage >= 60:
    grade = "C"
elif average_percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Display Results
print("\n----- RESULT -----")
print("Total Marks:", total_marks)
print("Average Percentage:", round(average_percentage, 2), "%")
print("Grade:", grade)