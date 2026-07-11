
import matplotlib.pyplot as plt
import os


def generate_sales_by_category_chart(df, output_path="charts/sales_by_category.png"):
   
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

    colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2", "#937860"]

    plt.figure(figsize=(9, 6))
    bars = plt.bar(category_sales.index, category_sales.values, color=colors[:len(category_sales)])

    plt.title("Total Sales by Category", fontsize=16, fontweight="bold")
    plt.xlabel("Category", fontsize=12)
    plt.ylabel("Total Sales ($)", fontsize=12)
    plt.xticks(rotation=20)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    # Har bar ke upar value dikhana (clean, readable look)
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height,
                  f"{height:,.0f}", ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    return output_path, category_sales


def explain_chart(category_sales):
   
    total = category_sales.sum()
    top_category = category_sales.idxmax()
    top_value = category_sales.max()
    percentage = (top_value / total) * 100

    explanation = (
        f"The '{top_category}' category contributes the highest total sales, "
        f"accounting for approximately {percentage:.1f}% of all transactions "
        f"({top_value:,.0f} out of {total:,.0f} total sales)."
    )
    return explanation
