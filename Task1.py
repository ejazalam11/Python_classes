def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def student_grades():
    students = {}  

    n = int(input("Enter number of students: "))

    for _ in range(n):
        name = input("\nEnter student name: ")

        math = int(input("Enter Math marks: "))
        science = int(input("Enter Science marks: "))
        english = int(input("Enter English marks: "))

        students[name] = {
            "Math": math,
            "Science": science,
            "English": english
        }

    # Print results
    print("\n===== Student Grades =====")
    print("{:<10} {:<8} {:<8} {:<8} {:<8} {:<6}".format(
        "Name", "Math", "Science", "English", "Avg", "Grade"
    ))
    print("-" * 50)

    for name, marks in students.items():
        avg = sum(marks.values()) / 3
        grade = calculate_grade(avg)
        print("{:<10} {:<8} {:<8} {:<8} {:<8.2f} {:<6}".format(
            name, marks["Math"], marks["Science"], marks["English"], avg, grade
        ))


student_grades()
