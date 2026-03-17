def get_numbers():
    print("Enter numbers separated by commas (e.g. 10, 20, 30):")
    user_input = input("> ")

    try:
        numbers = [float(num.strip()) for num in user_input.split(",")]
        return numbers
    except ValueError:
        print("❌ Invalid input. Please enter only numbers.")
        return get_numbers()


def analyze_data(numbers):
    total = sum(numbers)
    count = len(numbers)
    mean = total / count
    highest = max(numbers)
    lowest = min(numbers)

    return {
        "mean": mean,
        "count": count,
        "max": highest,
        "min": lowest
    }


def show_results(results):
    print("\n📊 Data Analysis Results:")
    print(f"Count: {results['count']}")
    print(f"Average (Mean): {results['mean']:.2f}")
    print(f"Highest Value: {results['max']}")
    print(f"Lowest Value: {results['min']}")

    # Insight
    if results['mean'] > 50:
        print("📈 Insight: The average is relatively high.")
    else:
        print("📉 Insight: The average is relatively low.")


def main():
    print("=== CLI Data Analyzer ===")
    numbers = get_numbers()
    results = analyze_data(numbers)
    show_results(results)


if __name__ == "__main__":
    main()