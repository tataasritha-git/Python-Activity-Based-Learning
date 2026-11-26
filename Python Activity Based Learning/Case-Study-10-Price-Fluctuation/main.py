# Case Study 10: Multi-Product Price Fluctuation Analysis
# Original assignment: Project 63

def read_positive_integer(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt).strip())
            if value >= minimum:
                return value
            print(f"Enter a whole number greater than or equal to {minimum}.")
        except ValueError:
            print("Invalid input: enter a whole number.")


def read_non_negative_number(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= 0:
                return value
            print("Price and threshold values cannot be negative.")
        except ValueError:
            print("Invalid input: enter a numeric value.")


def read_product_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Product name cannot be empty.")


def analyse_prices(product_name, prices, threshold):
    """Calculate consecutive changes and maximum absolute fluctuation."""
    percentage_changes = []
    fluctuation_values = []

    for index in range(1, len(prices)):
        previous_price = prices[index - 1]
        current_price = prices[index]

        if previous_price > 0:
            change = ((current_price - previous_price) / previous_price) * 100
            percentage_changes.append(change)
            fluctuation_values.append(abs(change))
        elif current_price == 0:
            percentage_changes.append(0.0)
            fluctuation_values.append(0.0)
        else:
            # A percentage change from a zero base is undefined.
            percentage_changes.append(None)

    if fluctuation_values:
        maximum_fluctuation = max(fluctuation_values)
    else:
        maximum_fluctuation = None

    flagged = (
        maximum_fluctuation is not None
        and maximum_fluctuation > threshold
    )

    return {
        "name": product_name,
        "prices": prices,
        "changes": percentage_changes,
        "maximum": maximum_fluctuation,
        "flagged": flagged,
    }


def collect_products(product_count, observation_count):
    products = []

    for product_index in range(1, product_count + 1):
        print(f"\nProduct {product_index}")
        name = read_product_name("Enter product name: ")
        prices = []

        for observation in range(1, observation_count + 1):
            price = read_non_negative_number(
                f"Enter price observation {observation}: "
            )
            prices.append(price)

        products.append((name, prices))

    return products


def display_report(results, threshold):
    print("\n============== PRICE FLUCTUATION REPORT ==============")
    print(f"Fluctuation threshold: {threshold:.2f}%")

    for result in results:
        print(f"\nProduct: {result['name']}")
        print("Historical prices:", ", ".join(f"{p:.2f}" for p in result["prices"]))
        print("Consecutive percentage changes:")

        for index, change in enumerate(result["changes"], start=1):
            if change is None:
                print(f"  Observation {index} to {index + 1}: N/A (previous price was zero)")
            else:
                print(f"  Observation {index} to {index + 1}: {change:+.2f}%")

        if result["maximum"] is None:
            print("Maximum fluctuation: N/A (no calculable percentage change)")
        else:
            print(f"Maximum fluctuation: {result['maximum']:.2f}%")

        if result["flagged"]:
            print("Status: EXCEEDS THRESHOLD")
        else:
            print("Status: Within threshold / no calculable fluctuation")

    flagged_products = [r["name"] for r in results if r["flagged"]]
    comparable = [r for r in results if r["maximum"] is not None]

    print("\nPRODUCTS EXCEEDING THRESHOLD")
    if flagged_products:
        for name in flagged_products:
            print("-", name)
    else:
        print("No products exceeded the supplied threshold.")

    print("\nGREATEST PRICE FLUCTUATION")
    if comparable:
        greatest = max(comparable, key=lambda item: item["maximum"])
        print(f"{greatest['name']} ({greatest['maximum']:.2f}%)")
    else:
        print("No calculable percentage fluctuations were available.")

    print("=======================================================")


def main():
    print("MULTI-PRODUCT PRICE FLUCTUATION ANALYSIS")
    product_count = read_positive_integer("Enter number of products: ")
    observation_count = read_positive_integer(
        "Enter number of historical price observations per product (minimum 2): ",
        minimum=2,
    )
    threshold = read_non_negative_number("Enter fluctuation threshold (%): ")

    product_data = collect_products(product_count, observation_count)
    results = []

    for name, prices in product_data:
        results.append(analyse_prices(name, prices, threshold))

    display_report(results, threshold)


if __name__ == "__main__":
    main()
