# Case Study 05 – Password Policy Validation

## Overview
This project validates sample passwords against a set of password-policy rules and explains every condition that fails.

**PDF reference:** Case Study 29 – Password Policy Validation Engine (page 3) from *Python Activity-Based Learning*.

## Files
- `problem_statement.md` – problem, objectives and assumptions
- `algorithm.md` – step-by-step algorithm
- `flowchart.png` – program flowchart
- `pseudocode.md` – language-independent logic
- `main.py` – Python implementation
- `test_cases.md` – test inputs and expected results
- `outputs/` – sample output screenshots
- `conclusion.md` – learning outcome

## How to run
1. Open this folder in VS Code or a terminal.
2. Run:
   ```bash
   python main.py
   ```
3. Enter a password when prompted.

## Policy used in this implementation
A password must:
1. Contain at least 8 characters.
2. Contain at least one uppercase letter.
3. Contain at least one lowercase letter.
4. Contain at least one digit.
5. Contain at least one special character.
6. Not contain the same character 3 or more times consecutively.
7. Not contain any prohibited substring: `password`, `admin`, or `1234` (case-insensitive).

These thresholds and prohibited terms are implementation assumptions because the assignment PDF describes the categories of checks but does not prescribe exact values.
