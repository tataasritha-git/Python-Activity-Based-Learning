# Algorithm

1. Start.
2. Read a string from the user.
3. Initialize an empty list named `runs`.
4. Check whether the input string is empty.
5. If the string is not empty:
   - Assign the first character to `current_character`.
   - Initialize `count = 1`.
6. Traverse the remaining characters using a for loop.
7. Compare each character with `current_character`.
8. If both characters are equal:
   - Increase `count` by 1.
9. Otherwise:
   - Store the previous character and its count as a tuple in `runs`.
   - Update `current_character` with the new character.
   - Reset `count = 1`.
10. After completing the loop, store the final character and its count.
11. Initialize an empty list named `encoded_parts`.
12. Traverse the `runs` list using tuple unpacking.
13. Generate an encoded group for each character and count.
14. Join all encoded groups using ` | `.
15. Calculate the original string length.
16. Calculate the encoded string length.
17. Display the original string, encoded string and both lengths.
18. Compare the two lengths.
19. If encoded length is smaller, display "Compression is BENEFICIAL".
20. Otherwise, display "Compression is NOT BENEFICIAL".
21. Stop.