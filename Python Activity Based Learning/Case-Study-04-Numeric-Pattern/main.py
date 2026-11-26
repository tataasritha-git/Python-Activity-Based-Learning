
print("===== HOLLOW DIAMOND NUMERIC PATTERN =====")

size_input = input("Enter diamond size: ")

if not size_input.isdigit() or int(size_input) <= 0:

    print("Invalid dimension! Enter a positive integer.")

else:

    size = int(size_input)

    total_rows = (2 * size) - 1

    for row in range(1, total_rows + 1):

        # Determine the current diamond level

        if row <= size:
            level = row
        else:
            level = total_rows - row + 1

        # Calculate leading spaces

        leading_spaces = size - level

        # Generate the hollow diamond

        if level == 1:

            print(" " * leading_spaces + str(level))

        else:

            inner_spaces = (2 * level) - 3

            print(
                " " * leading_spaces
                + str(level)
                + " " * inner_spaces
                + str(level)
            )

    print("===== PATTERN GENERATED SUCCESSFULLY =====")