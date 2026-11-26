# Problem Statement

## Title
Text Compression Using Character Runs

## Problem Description
Develop a Python program that compresses a given string by grouping consecutive repeated characters and counting their occurrences.

The program should generate an encoded representation of the input string and compare the original string length with the encoded string length. It should also determine whether compression is beneficial.

## Objectives
1. Accept a string from the user.
2. Identify consecutive repeated characters.
3. Count the occurrences of each character.
4. Generate an encoded representation.
5. Calculate the original and encoded string lengths.
6. Compare both lengths.
7. Display whether compression is beneficial.

## Assumptions
1. The program accepts letters, numbers, spaces and special characters.
2. Only consecutive repeated characters are grouped.
3. Non-consecutive repeated characters are treated as separate groups.
4. Each group is represented as `character(count)`.
5. Groups are separated using ` | `.
6. Compression is beneficial only when the encoded length is smaller than the original length.
7. If both lengths are equal, compression is not beneficial.
8. An empty string is also accepted.

## Input
A string entered by the user.

## Output
- Original string
- Encoded string
- Original string length
- Encoded string length
- Compression efficiency result