# Pseudocode

```text
START

INPUT number_of_students
INPUT number_of_subjects

INPUT student_names
INPUT subject_names

INITIALIZE marks = empty list

FOR each student

    INITIALIZE student_marks = empty list

    FOR each subject

        INPUT mark

        WHILE mark < 0 OR mark > 100
            DISPLAY "Invalid marks"
            INPUT mark
        END WHILE

        APPEND mark to student_marks

    END FOR

    APPEND student_marks to marks

END FOR


// Student-wise analysis

INITIALIZE student_totals = empty list

FOR each student_marks in marks

    SET total = 0

    FOR each mark in student_marks
        total = total + mark
    END FOR

    SET average = total / number_of_subjects

    APPEND total to student_totals

    DISPLAY student total and average

END FOR


// Find top performers

SET highest_total = maximum value in student_totals

FOR each student

    IF student total = highest_total
        DISPLAY student as top performer
    END IF

END FOR


// Subject-wise analysis

FOR each subject column

    SET subject_total = 0

    FOR each student row

        subject_total = subject_total + marks[row][column]

    END FOR

    SET subject_average = subject_total / number_of_students

    DISPLAY subject total and average

    IF subject_average < 50
        DISPLAY subject as low-performing
    END IF

END FOR

STOP
```