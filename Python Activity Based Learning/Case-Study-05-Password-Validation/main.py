# Case Study 05: Password Policy Validation Engine

def validate_password(password):
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    repeated_run = False
    failed_rules = []

    # Check character categories
    for ch in password:
        if ch >= "A" and ch <= "Z":
            has_upper = True
        elif ch >= "a" and ch <= "z":
            has_lower = True
        elif ch >= "0" and ch <= "9":
            has_digit = True
        else:
            has_special = True

    # Check minimum length
    if len(password) < 8:
        failed_rules.append("Minimum length: password must contain at least 8 characters.")

    # Check required character categories
    if not has_upper:
        failed_rules.append("Uppercase: include at least one uppercase letter.")
    if not has_lower:
        failed_rules.append("Lowercase: include at least one lowercase letter.")
    if not has_digit:
        failed_rules.append("Digit: include at least one number.")
    if not has_special:
        failed_rules.append("Special character: include at least one special character.")

    # Check for 3 or more identical consecutive characters
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count = count + 1
            if count >= 3:
                repeated_run = True
        else:
            count = 1

    if repeated_run:
        failed_rules.append(
            "Repetition: do not use the same character 3 or more times consecutively."
        )

    # Check prohibited substrings (case-insensitive)
    lower_password = password.lower()
    prohibited_words = ["password", "admin", "1234"]

    for word in prohibited_words:
        if word in lower_password:
            failed_rules.append(
                "Prohibited substring: do not include '" + word + "'."
            )

    # Display validation report
    print("\n========== PASSWORD VALIDATION REPORT ==========")
    print("Password entered:", password)
    print("Minimum length:", "PASS" if len(password) >= 8 else "FAIL")
    print("Uppercase letter:", "PASS" if has_upper else "FAIL")
    print("Lowercase letter:", "PASS" if has_lower else "FAIL")
    print("Digit:", "PASS" if has_digit else "FAIL")
    print("Special character:", "PASS" if has_special else "FAIL")
    print("Repeated characters:", "FAIL" if repeated_run else "PASS")
    print("Prohibited substring:", "FAIL" if any(
        word in lower_password for word in prohibited_words
    ) else "PASS")

    if len(failed_rules) == 0:
        print("\nResult: PASSWORD IS VALID")
        print("All password policy rules are satisfied.")
    else:
        print("\nResult: PASSWORD IS INVALID")
        print("Reasons:")
        for reason in failed_rules:
            print("-", reason)

    print("================================================")


def main():
    print("PASSWORD POLICY VALIDATION ENGINE")
    password = input("Enter a password to validate: ")
    validate_password(password)


if __name__ == "__main__":
    main()
