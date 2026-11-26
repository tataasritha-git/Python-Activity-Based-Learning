# Test Cases

The following test cases use the assumptions documented in `problem_statement.md`.

| Test | Input | Expected result | Reason |
|---|---|---|---|
| 1 | `Harsha@2026` | Valid | Meets all rules |
| 2 | `harsha@2026` | Invalid | Missing uppercase letter |
| 3 | `HARSHA@2026` | Invalid | Missing lowercase letter |
| 4 | `Harsha@` | Invalid | Fewer than 8 characters and no digit |
| 5 | `Harsha2026` | Invalid | Missing special character |
| 6 | `Haaa@1234x` | Invalid | Repeated run and prohibited substring `1234` |
| 7 | `Admin@2026x` | Invalid | Contains prohibited substring `admin` |
| 8 | `Good@Pass9` | Valid | Meets all rules; `Pass` is not the prohibited word `password` |

## How to verify
Run `python main.py` separately for each input and compare the displayed report with the expected result above.
