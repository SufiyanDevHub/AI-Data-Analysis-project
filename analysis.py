

import pandas as pd


def load_dataset(csv_path):
    
    df = pd.read_csv(csv_path, encoding="latin1")
    return df


def dataset_summary(df):
    summary = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "data_types": df.dtypes.astype(str).to_dict(),
    }
    return summary


def print_summary(summary):
   
    print("\n===== DATASET SUMMARY =====")
    print(f"Total Rows      : {summary['rows']}")
    print(f"Total Columns   : {summary['columns']}")
    print(f"Column Names    : {', '.join(summary['column_names'])}")

    print("\nMissing Values per Column:")
    for col, missing in summary["missing_values"].items():
        print(f"   - {col}: {missing}")

    print("\nData Types:")
    for col, dtype in summary["data_types"].items():
        print(f"   - {col}: {dtype}")
    print("============================\n")


def basic_statistics(df):
   
    numeric_df = df.select_dtypes(include="number")
    stats = {
        "average": numeric_df.mean(numeric_only=True).round(2).to_dict(),
        "maximum": numeric_df.max(numeric_only=True).to_dict(),
        "minimum": numeric_df.min(numeric_only=True).to_dict(),
    }
    return stats


def category_distribution(df, column):
  
    counts = df[column].value_counts()
    percentages = (counts / counts.sum() * 100).round(2)
    return counts, percentages


def answer_question(df, question):

    q = question.lower()

  
    if "highest sales" in q or "most sales" in q or "top product" in q:
        grouped = df.groupby("Product Name")["Sales"].sum()
        top_product = grouped.idxmax()
        top_value = grouped.max()
        return f"'{top_product}' generated the highest sales, totaling {top_value:,.2f}."

   
    elif "average sales" in q or "average order" in q:
        avg_sales = df["Sales"].mean()
        return f"The average sales value per order is approximately {avg_sales:,.2f}."

  
    elif "maximum orders" in q or "most orders" in q:
        counts = df["City"].value_counts()
        top_city = counts.idxmax()
        top_count = counts.max()
        return f"'{top_city}' has the maximum number of orders, with {top_count} orders."


    elif "category" in q and ("most frequent" in q or "most common" in q or "appears most" in q):
        counts = df["Category"].value_counts()
        top_cat = counts.idxmax()
        top_cat_count = counts.max()
        return f"'{top_cat}' is the most frequent category, appearing {top_cat_count} times."

   
    elif "segment" in q and ("highest sales" in q or "most sales" in q):
        grouped = df.groupby("Segment")["Sales"].sum()
        top_segment = grouped.idxmax()
        top_value = grouped.max()
        return f"'{top_segment}' segment generated the highest sales, totaling {top_value:,.2f}."

    else:
        return "Sorry, this question is not recognized. Please try a different question."
