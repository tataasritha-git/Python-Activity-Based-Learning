# Problem Statement

## Title
Password Policy Validation Engine

## Problem
Develop a Python program that checks sample password strings against minimum-length, character-category, repetition and prohibited-substring rules. The program must report whether each password is valid and explain every condition that it fails.

## Objectives
- Check whether a password meets the minimum length.
- Check for uppercase letters, lowercase letters, digits and special characters.
- Detect a character repeated three or more times consecutively.
- Detect prohibited substrings without considering letter case.
- Display a clear pass/fail result and the reasons for failure.

## Assumptions
The PDF does not provide exact policy thresholds. For this implementation:
1. Minimum length is 8 characters.
2. At least one uppercase letter is required.
3. At least one lowercase letter is required.
4. At least one digit is required.
5. At least one special character is required. A special character is any character that is not an English letter or digit.
6. Three or more identical characters in a row are not allowed.
7. The prohibited substrings are `password`, `admin` and `1234`. Matching is case-insensitive.
8. Spaces are treated as special characters by this simple implementation.
9. The program checks one password entered by the user at a time.
