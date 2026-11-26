# Test Cases

## Test Case 1: Normal Student Marks

**Input Matrix:**

| Student | Python | Maths | Physics | English |
|---|---:|---:|---:|---:|
| Ravi | 80 | 75 | 85 | 90 |
| Harsha | 90 | 95 | 85 | 80 |
| Kumar | 70 | 65 | 75 | 80 |
| Priya | 85 | 80 | 90 | 95 |
| Sneha | 60 | 70 | 65 | 75 |

**Expected Results:**

- Harsha is the top performer with 350 marks.
- All subject averages are above 50.
- No low-performing subjects.

## Test Case 2: Low Subject Average

**Input Matrix:**

| Student | Python | Maths | Physics |
|---|---:|---:|---:|
| Ravi | 80 | 30 | 70 |
| Harsha | 90 | 40 | 85 |
| Kumar | 70 | 50 | 75 |

**Expected Results:**

- Harsha is the top performer with 215 marks.
- Maths average = 40.
- Maths is identified as a low-performing subject.

## Test Case 3: Multiple Top Performers

**Input Matrix:**

| Student | Python | Maths |
|---|---:|---:|
| Ravi | 90 | 80 |
| Harsha | 85 | 85 |
| Kumar | 70 | 75 |

**Expected Results:**

- Ravi total = 170.
- Harsha total = 170.
- Both Ravi and Harsha are top performers.

## Test Case 4: All Students Have Equal Marks

**Input Matrix:**

| Student | Python | Maths |
|---|---:|---:|
| Ravi | 60 | 70 |
| Harsha | 60 | 70 |
| Kumar | 60 | 70 |

**Expected Results:**

- All students have 130 marks.
- All three students are top performers.
- No low-performing subjects.

## Test Case 5: Invalid Marks

**Input:** -10 or 110

**Expected Result:**

The program should display an invalid marks message and request the marks again.

## Test Case 6: Subject Average Exactly 50

**Input Matrix:**

| Student | Python | Maths |
|---|---:|---:|
| Ravi | 50 | 70 |
| Harsha | 50 | 80 |

**Expected Results:**

- Python average = 50.
- Python is not classified as low-performing because the condition is strictly below 50.

## Result

The test cases verify student-wise calculations, subject-wise calculations, top performer identification, low-performing subject detection and marks validation.