# Case Study 09: Food Waste Monitoring System
# Original assignment: Project 53

def read_non_negative_integer(prompt):
    """Read and validate a non-negative whole number."""
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number < 0:
                print("Invalid input: enter a non-negative whole number.")
            else:
                return number
        except ValueError:
            print("Invalid input: enter a whole number.")


def read_positive_integer(prompt):
    """Read and validate a positive whole number."""
    while True:
        number = read_non_negative_integer(prompt)
        if number == 0:
            print("Enter a number greater than zero.")
        else:
            return number


def read_percentage(prompt):
    """Read a percentage in the range 0 to 100."""
    while True:
        try:
            value = float(input(prompt).strip())
            if 0 <= value <= 100:
                return value
            print("Enter a percentage from 0 to 100.")
        except ValueError:
            print("Invalid input: enter a numeric percentage.")


def collect_day_data(day_number):
    """Collect one day's counts and ensure they reconcile."""
    while True:
        print(f"\nDay {day_number}")
        prepared = read_non_negative_integer("Meals prepared: ")
        served = read_non_negative_integer("Meals served: ")
        leftovers = read_non_negative_integer("Leftover meals: ")

        if served + leftovers > prepared:
            print("Invalid record: served meals + leftovers cannot exceed meals prepared.")
            print("Please enter the day's values again.")
            continue

        if prepared == 0 and (served != 0 or leftovers != 0):
            print("If no meals were prepared, served and leftover counts must both be zero.")
            continue

        return prepared, served, leftovers


def analyse_food_waste(records, acceptable_limit):
    """Calculate daily percentages, totals, and days exceeding the limit."""
    results = []
    exceeded_days = []
    total_prepared = 0
    total_served = 0
    total_leftovers = 0

    for day_number, prepared, served, leftovers in records:
        if prepared == 0:
            percentage = 0.0
        else:
            percentage = (leftovers / prepared) * 100

        results.append((day_number, prepared, served, leftovers, percentage))

        if percentage > acceptable_limit:
            exceeded_days.append(day_number)

        total_prepared += prepared
        total_served += served
        total_leftovers += leftovers

    if total_prepared == 0:
        overall_percentage = 0.0
    else:
        overall_percentage = (total_leftovers / total_prepared) * 100

    return (results, exceeded_days, total_prepared, total_served,
            total_leftovers, overall_percentage)


def display_report(records, acceptable_limit):
    (results, exceeded_days, total_prepared, total_served,
     total_leftovers, overall_percentage) = analyse_food_waste(
        records, acceptable_limit
    )

    print("\n================ FOOD WASTE REPORT ================")
    print(f"Acceptable wastage limit: {acceptable_limit:.2f}%")
    print()
    print(f"{'Day':<8}{'Prepared':>12}{'Served':>12}{'Leftovers':>12}{'Waste %':>12}")
    print("-" * 56)

    for day, prepared, served, leftovers, percentage in results:
        print(f"{day:<8}{prepared:>12}{served:>12}{leftovers:>12}{percentage:>11.2f}%")

    print("\nDAYS EXCEEDING ACCEPTABLE LIMIT")
    if exceeded_days:
        for day in exceeded_days:
            print(f"Day {day}: wastage is above {acceptable_limit:.2f}%.")
    else:
        print("No day exceeded the acceptable wastage limit.")

    print("\nMONITORING PERIOD SUMMARY")
    print(f"Total meals prepared : {total_prepared}")
    print(f"Total meals served   : {total_served}")
    print(f"Total leftovers      : {total_leftovers}")
    print(f"Overall wastage      : {overall_percentage:.2f}%")
    print("====================================================")


def main():
    print("FOOD WASTE MONITORING SYSTEM")
    number_of_days = read_positive_integer("Enter number of monitoring days: ")
    acceptable_limit = read_percentage("Enter acceptable wastage limit (%): ")

    records = []
    for day in range(1, number_of_days + 1):
        prepared, served, leftovers = collect_day_data(day)
        records.append((day, prepared, served, leftovers))

    display_report(records, acceptable_limit)


if __name__ == "__main__":
    main()
