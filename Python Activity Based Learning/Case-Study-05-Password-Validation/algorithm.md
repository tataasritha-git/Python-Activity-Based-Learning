# Algorithm

1. Start the program.
2. Read a password from the user.
3. Set the uppercase, lowercase, digit and special-character flags to false.
4. Traverse every character in the password:
   - Set the uppercase flag if the character is an uppercase English letter.
   - Set the lowercase flag if it is a lowercase English letter.
   - Set the digit flag if it is a digit.
   - Otherwise, set the special-character flag.
5. Check whether the password length is at least 8.
6. Check whether each required character category is present.
7. Traverse the password to find three or more identical consecutive characters.
8. Convert the password to lowercase and search for each prohibited substring.
9. Display the result of every rule.
10. If all rules pass, display `Password is VALID`; otherwise display `Password is INVALID` and list the failed rules.
11. Stop.
