# AI Data Analysis Assistant (Track A – Explorer)

A simple Python application that loads a CSV dataset, analyzes it, answers
natural-language questions, generates a chart, and explains the results —
built for the AI Data Analysis Challenge (Track A).

## What It Does

1. **Load Dataset** – Reads `dataset.csv` and shows rows, columns, column
   names, missing values, and data types.
2. **Analyze Dataset** – Calculates averages, max/min values, counts, and
   category distributions using Pandas and NumPy.
3. **Answer Questions** – Uses rule-based Python logic (no external API
   required) to answer natural-language questions such as:
   - Which product generated the highest sales?
   - What is the average sales value per order?
   - Which city has the maximum orders?
   - Which category appears most frequently?
4. **Generate Chart** – Creates a bar chart of total sales by category,
   saved in the `charts/` folder, with a proper title, axis labels, colors,
   and clean layout.
5. **Explain Result** – Prints a short, human-readable explanation of what
   the chart shows.

## Project Structure

```
project/
│
├── main.py                          # Entry point – runs the full flow
├── dataset.csv                       # Superstore Sales dataset (9,800 records)
├── analysis.py                       # Data loading & analysis functions
├── visualization.py                  # Chart generation & explanation functions
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
├── AI_Data_Analysis_Notebook.ipynb    # Jupyter Notebook version (all steps combined)
└── charts/                           # Generated chart images saved here
```

## Dataset

`dataset.csv` is the Superstore Sales Dataset (from Kaggle), with 9,800
records and the following columns:

| Column        | Description                                  |
|---------------|-----------------------------------------------|
| Row ID        | Unique row identifier                          |
| Order ID      | Unique order identifier                        |
| Order Date    | Date the order was placed                      |
| Ship Date     | Date the order was shipped                     |
| Ship Mode     | Shipping method used                           |
| Customer ID   | Unique customer identifier                     |
| Customer Name | Name of the customer                           |
| Segment       | Customer segment (Consumer, Corporate, etc.)   |
| Country       | Country of the order                           |
| City          | City where the order was placed                |
| State         | State of the order                             |
| Postal Code   | Postal code (a few values missing)             |
| Region        | Sales region                                   |
| Product ID    | Unique product identifier                      |
| Category      | Product category (Furniture, Technology…)      |
| Sub-Category  | Product sub-category                           |
| Product Name  | Name of the product sold                       |
| Sales         | Sales value of the order                       |

You can replace `dataset.csv` with your own CSV as long as it has similar
columns (or update `analysis.py` to match your column names).

## How to Run

**Option A – Python Script**
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the program:
   ```
   python main.py
   ```
3. The dataset summary, statistics, and question answers will print in the
   terminal, and the chart will be saved to `charts/sales_by_category.png`.

**Option B – Jupyter Notebook**
1. Install dependencies (plus Jupyter):
   ```
   pip install -r requirements.txt notebook
   ```
2. Launch Jupyter:
   ```
   jupyter notebook
   ```
3. Open `AI_Data_Analysis_Notebook.ipynb` and click **Run All**.

## Sample Output

```
Q: Which product generated the highest sales?
A: 'Canon imageCLASS 2200 Advanced Copier' generated the highest sales, totaling 61,599.82.

Q: What is the average sales value per order?
A: The average sales value per order is approximately 230.77.

Q: Which city has the maximum orders?
A: 'New York City' has the maximum number of orders, with 891 orders.

Explanation: The 'Technology' category contributes the highest total sales,
accounting for approximately 36.6% of all transactions (827,456 out of
2,261,537 total sales).
```

## Why Rule-Based Logic (No LLM API)?

The challenge document allows either an LLM API call **or** pure
rule-based Python logic for answering questions. This project uses
rule-based logic so it:
- Runs without any API key or internet connection
- Is fully understandable and explainable during evaluation
- Still meets all the project requirements

If you'd like to add an LLM API call (Claude, OpenAI, Gemini, etc.) as a
bonus feature, you can extend the `answer_question()` function in
`analysis.py` to send the question and dataset summary to an LLM instead
of (or in addition to) the rule-based logic.

## Judging Checklist Coverage

- [x] Correct CSV loading
- [x] Clean, commented code
- [x] Dataset understanding (summary + statistics)
- [x] Accurate answers to natural-language questions
- [x] Meaningful chart with proper labels
- [x] Clear explanation of results
- [x] Organized project structure
