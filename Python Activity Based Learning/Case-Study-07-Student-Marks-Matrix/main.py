
# Case Study 07: Student Marks Matrix Analysis

students = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))

student_names = []
subject_names = []
marks = []

# Input student names
for i in range(students):
    name = input("Enter student name: ")
    student_names.append(name)

# Input subject names
for i in range(subjects):
    subject = input("Enter subject name: ")
    subject_names.append(subject)

# Input marks using nested lists
for i in range(students):

    student_marks = []

    print("\nEnter marks for", student_names[i])

    for j in range(subjects):

        mark = int(input("Enter " + subject_names[j] + " marks: "))

        while mark < 0 or mark > 100:
            print("Invalid marks! Enter between 0 and 100.")
            mark = int(input("Enter marks again: "))

        student_marks.append(mark)

    marks.append(student_marks)


# Student-wise analysis
student_totals = []
student_averages = []

print("\n========== STUDENT-WISE ANALYSIS ==========")

for i in range(students):

    total = 0

    for j in range(subjects):
        total = total + marks[i][j]

    average = total / subjects

    student_totals.append(total)
    student_averages.append(average)

    print("\nStudent:", student_names[i])
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))


# Find top performers
highest_total = max(student_totals)

print("\n========== TOP PERFORMER(S) ==========")

for i in range(students):

    if student_totals[i] == highest_total:
        print(student_names[i], "- Total:", highest_total)


# Subject-wise analysis
print("\n========== SUBJECT-WISE ANALYSIS ==========")

low_subjects = []

for j in range(subjects):

    total = 0

    for i in range(students):
        total = total + marks[i][j]

    average = total / students

    print("\nSubject:", subject_names[j])
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))

    if average < 50:
        low_subjects.append(subject_names[j])


# Display low-performing subjects
print("\n========== LOW-PERFORMING SUBJECTS ==========")

if len(low_subjects) > 0:

    for subject in low_subjects:
        print(subject)

else:
    print("No low-performing subjects.")

print("\n============================================")
