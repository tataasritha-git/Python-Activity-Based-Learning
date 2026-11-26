# Algorithm

1. Start the program.
2. Ask the user to enter the diamond size.
3. Validate whether the input is a positive integer.
4. If the input is invalid:
   - Display an error message.
   - Stop the program.
5. Calculate the total number of rows using the formula:

   Total Rows = (2 × Size) - 1

6. Start a loop from the first row to the last row.
7. Determine the current level of the diamond:
   - For the upper half, use the current row number.
   - For the lower half, calculate the level in reverse order.
8. Calculate the leading spaces.
9. If the current level is 1, print only the number.
10. Otherwise:
    - Print the number.
    - Print the required inner spaces.
    - Print the same number again.
11. Repeat until all rows are printed.
12. Stop the program.