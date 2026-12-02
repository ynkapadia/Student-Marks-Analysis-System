
# ==========================================
#       STUDENT MARKS ANALYSIS SYSTEM
# ==========================================

# ===== 1. INITIALISATION =====

students = []


# ===== 2. GET STUDENT DETAILS =====

def get_student_details():

    print("\n===== Student Information =====")

    name = input("Enter your Name: ")
    enrollment_no = input("Enter your Enrollment Number: ")
    college_name = input("Enter your College Name: ")

    return name, enrollment_no, college_name


# ===== 3. INPUT SUBJECT MARKS =====

def input_subject_marks():

    grade = {}

    while True:
        try:
            total_subjects = int(input("\nEnter Total Number of Subjects: "))

            if total_subjects > 0:
                break
            else:
                print("Please enter at least 1 subject.")

        except ValueError:
            print("Please enter a valid number.")

    for sub in range(total_subjects):

        subject = input("\nEnter Subject Name: ").strip()

        while subject == "" or subject in grade:
            if subject == "":
                print("Subject name cannot be empty.")
            else:
                print("This subject has already been entered.")

            subject = input("Enter Subject Name: ").strip()

        while True:
            try:
                marks = int(input(f"Enter Marks for {subject}: "))

                if 0 <= marks <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter valid marks.")

        grade[subject] = marks

    return grade


# ===== 4. CALCULATE TOTAL AND AVERAGE =====

def calculate_average(grade):

    total = sum(grade.values())
    num_of_sub = len(grade)

    average = total / num_of_sub

    return total, average


# ===== 5. CALCULATE GRADE =====

def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ===== 6. CHECK PASS OR FAIL =====

def check_result(grade):

    for subject, marks in grade.items():

        if marks < 35:
            return "FAIL"

    return "PASS"


# ===== 7. DISPLAY STUDENT REPORT =====

def display_report(student):

    print("\n================================")
    print("       STUDENT RESULT REPORT")
    print("================================")

    print("Student Name:", student["name"])
    print("Enrollment Number:", student["enrollment_no"])
    print("College Name:", student["college_name"])

    print("\n===== Subject Performance =====")

    for subject, marks in student["marks"].items():
        print(f"{subject}: {marks}/100")

    print("\n===== Academic Performance =====")

    print("Total Marks:", student["total"])
    print(f"Average: {student['average']:.2f}%")
    print("Grade:", student["final_grade"])
    print("Final Result:", student["result"])

    print("================================")


# ===== 8. DISPLAY ALL STUDENTS =====

def display_all_students():

    print("\n==============================================")
    print("             ALL STUDENTS SUMMARY")
    print("==============================================")

    for student in students:

        print("\nStudent Name:", student["name"])
        print("Enrollment Number:", student["enrollment_no"])
        print("Total Marks:", student["total"])
        print(f"Average: {student['average']:.2f}%")
        print("Grade:", student["final_grade"])
        print("Result:", student["result"])

        print("----------------------------------------------")


# ===== 9. MAIN PROGRAM =====

def main():

    while True:

        name, enrollment_no, college_name = get_student_details()

        grade = input_subject_marks()

        total, average = calculate_average(grade)

        final_grade = calculate_grade(average)

        result = check_result(grade)

        # Store student information in a dictionary

        student = {
            "name": name,
            "enrollment_no": enrollment_no,
            "college_name": college_name,
            "marks": grade,
            "total": total,
            "average": average,
            "final_grade": final_grade,
            "result": result
        }

        # Add student to the list

        students.append(student)

        display_report(student)

        choice = input("\nDo you want to add another student? (yes/no): ").lower()

        if choice != "yes":
            break

    display_all_students()


# ===== 10. RUN APPLICATION =====

if __name__ == "__main__":
    main()
