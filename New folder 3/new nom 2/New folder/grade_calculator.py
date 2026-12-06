# Student Grade Calculator

# Take student's name
name = input("Enter student name: ")

# Take marks for three subjects
math_marks = float(input("Enter Math marks: "))
english_marks = float(input("Enter English marks: "))
python_marks = float(input("Enter Python marks: "))

# Check marks validation
if (
    math_marks < 0 or math_marks > 100 or
    english_marks < 0 or english_marks > 100 or
    python_marks < 0 or python_marks > 100
):
    print("\nInvalid marks! Marks must be between 0 and 100.")

else:
    # Calculate average marks
    average = (math_marks + english_marks + python_marks) / 3

    # Determine grade
    if average >= 80:
        grade = "A+"
    elif average >= 70:
        grade = "A"
    elif average >= 60:
        grade = "A-"
    elif average >= 50:
        grade = "B"
    elif average >= 40:
        grade = "C"
    else:
        grade = "F"

    # Display student information
    print("\nStudent Name:", name)
    print(f"Average Marks: {average:.2f}")
    print("Final Grade:", grade)


