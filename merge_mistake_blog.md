# 🔍 How Merge Can Mislead: Real Lessons from a Sales Data Project with Pandas

---

## 📌 Introduction

Merging datasets is one of the most common tasks in data science — it happens everywhere. But here’s something I learned the hard way: merging can have a **trap** — a hidden one.

In this blog, I’ll share a real mistake I made while working with **pandas.merge()** in Python. You’ll see how it led to **inflated revenues** and misleading insights — and how I fixed it.

---

## 🧪 The Data Setup

### 🔧 Project Setup

I was analyzing daily sales using two CSV files when I noticed something was off in the results.

- **`sales.csv`** – Per-order sales data from customers  
- **`products.csv`** – Product info including price and total quantities sold

### 🎯 The Goal

My goal was to calculate `Expected Revenue` per customer, product, and month.

```python
import pandas as pd

sales_df = pd.read_csv('sales.csv')
product_df = pd.read_csv('products.csv')
```

### 🧾 Sample `sales.csv`

| OrderID | Customer | Product  | Category   | Amount | Date       |
|---------|----------|----------|------------|--------|------------|
| 1001    | Alice    | Book     | Stationery | 12.99  | 01-01-2023 |
| 1002    | Bob      | Pen      | Stationery | 1.99   | 02-01-2023 |
| 1003    | Alice    | Notebook | Stationery | 3.49   | 03-01-2023 |
| 1004    | David    | Book     | Stationery | 12.99  | 04-01-2023 |
| 1005    | Alice    | Pen      | Stationery | 1.99   | 05-01-2023 |
| 1006    | Bob      | Pen      | Stationery | 1.99   | 06-01-2023 |
| 1007    | Eve      | Notebook | Stationery | 3.49   | 07-01-2023 |

### 🧾 Sample `products.csv`

| Product  | Category   | Price | Quantity | Final Amount |
|----------|------------|-------|----------|---------------|
| Book     | Stationery | 12.99 | 2        | 25.98         |
| Pen      | Stationery | 1.99  | 5        | 9.95          |
| Notebook | Stationery | 3.49  | 7        | 24.43         |

---

## ❌ The Mistake: Merge Gone Wrong

I tried this:

```python
merged_df = pd.merge(sales_df, product_df, on='Product', how='left')
merged_df['Expected_Revenue'] = merged_df['Price'] * merged_df['Quantity']
```

But the `Quantity` in `products.csv` was **pre-aggregated**.

🚩 **Problem**: Each sales row got the *same total quantity*, causing **inflated revenue**.

### Result:

```
Customer-wise Revenue:
Alice    60.36
Bob      19.90
David    25.98
Eve      24.43
```

---

## 🤯 Why It Happens: Pandas Behavior

When you merge a table containing **total values** into **detailed order data**, pandas repeats those totals for every matching row.

This leads to **double-counting**, inflating your analysis.

### ⚠️ Lesson

- Don’t merge aggregated data into row-level data unless you're absolutely sure it’s safe.
- Only merge basic details like `Price`, not totals like `Quantity` or `Final_Amount`.
- Do calculations inside the detailed `sales.csv` where each row shows real transactions.

---

## ✅ The Fix: Better Logic

```python
# Use actual order-level quantity if available:
merged_df['Expected_Revenue'] = merged_df['Price'] * merged_df['Order_Quantity']
```

Or:

```python
# If only price is needed, skip quantity
merged_df['Expected_Revenue'] = merged_df['Price']
```

---

## 🧠 What I Learned

- ❌ Don’t mix **grouped data** with **raw row-level data** unless you're really sure.  
- ✅ Always check if **row counts change** after merging.  
- ⚠️ Always validate what’s getting duplicated silently.  
- 🧠 **pandas is silent — be smarter than your tool.**

---

## 🚀 Final Thoughts & GitHub Link

Even a tiny merge mistake can lead to inflated dashboards, reports, or even corrupt an ML pipeline.

🗂️ **GitHub Notebook**: [Coming soon]

💬 **Faced similar issues?** DM me or drop a comment — let’s debug the world together.

---