

from analysis import (
    load_dataset,
    dataset_summary,
    print_summary,
    basic_statistics,
    category_distribution,
    answer_question,
)
from visualization import generate_sales_by_category_chart, explain_chart


def main():
    csv_path = "dataset.csv"

    
    print("Loading dataset...")
    df = load_dataset(csv_path)

    summary = dataset_summary(df)
    print_summary(summary)

    
    stats = basic_statistics(df)
    print("===== BASIC STATISTICS =====")
    print("Averages:", stats["average"])
    print("Maximums:", stats["maximum"])
    print("Minimums:", stats["minimum"])

    counts, percentages = category_distribution(df, "Category")
    print("\nCategory Distribution (%):")
    print(percentages)
    print("=============================\n")

    questions = [
        "Which product generated the highest sales?",
        "What is the average sales value per order?",
        "Which city has the maximum orders?",
    ]

    print("===== QUESTION ANSWERING =====")
    for q in questions:
        answer = answer_question(df, q)
        print(f"Q: {q}")
        print(f"A: {answer}\n")
    print("===============================\n")

    
    print("Generating chart...")
    chart_path, category_sales = generate_sales_by_category_chart(df)
    print(f"Chart saved at: {chart_path}\n")


    explanation = explain_chart(category_sales)
    print("===== EXPLANATION =====")
    print(explanation)
    print("========================")


if __name__ == "__main__":
    main()
