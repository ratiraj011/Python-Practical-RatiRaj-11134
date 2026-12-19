# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 01
# QUESTION NO : 1.3

# Student Performance Analysis using Nested Tuples

students = ()

# Accept number of students
n = int(input("Enter number of students: "))

# Input student details
for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")

    marks = ()
    for j in range(4):
        while True:
            mark = float(input(f"Enter marks of Subject {j + 1}: "))

            if 0 <= mark <= 100:
                marks += (mark,)
                break
            else:
                print("Invalid marks! Enter marks between 0 and 100.")

    # Store details as nested tuple
    student = (roll_no, name, marks)
    students += (student,)


# Calculate student performance
results = ()
subject_totals = [0, 0, 0, 0]
pass_count = 0

for student in students:

    # Tuple unpacking
    roll_no, name, marks = student
    m1, m2, m3, m4 = marks

    total = m1 + m2 + m3 + m4
    percentage = total / 4

    # Grade calculation
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    # Check whether student passed all subjects
    if all(mark >= 40 for mark in marks):
        pass_count += 1

    # Calculate subject totals
    for j in range(4):
        subject_totals[j] += marks[j]

    # Store calculated results
    results += ((roll_no, name, total, percentage, grade),)


# Display student results
print("\n========== STUDENT RESULT ==========")

print(f"{'Roll No':<10}{'Name':<15}{'Total':<10}{'Percentage':<15}{'Grade'}")

for roll_no, name, total, percentage, grade in results:
    print(f"{roll_no:<10}{name:<15}{total:<10.2f}{percentage:<15.2f}{grade}")


# Find topper and lowest scorer
topper = results[0]
lowest = results[0]

for result in results:
    if result[3] > topper[3]:
        topper = result

    if result[3] < lowest[3]:
        lowest = result

print("\n========== CLASS PERFORMANCE ==========")

print(f"Class Topper: {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest Scorer: {lowest[1]} ({lowest[3]:.2f}%)")


# Subject-wise averages
print("\n========== SUBJECT-WISE AVERAGES ==========")

for i in range(4):
    average = subject_totals[i] / n
    print(f"Subject {i + 1} Average: {average:.2f}")


# Students passing all subjects
print("\nStudents passing all subjects:", pass_count)


# Rank students according to percentage
ranked_students = tuple(
    (result[1], result[3])
    for result in sorted(results, key=lambda x: x[3], reverse=True)
)

print("\n========== STUDENT RANKING ==========")

for rank, (name, percentage) in enumerate(ranked_students, start=1):
    print(f"Rank {rank}: {name:<15} {percentage:.2f}%")

print("\nOriginal Nested Tuple:")
print(students)