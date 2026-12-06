"""
ISM2411 Capstone — Finance Analysis
Author: Saydie Hendrix
Date:   December 6th 2026

Business Questions:
  1. How does average loan profit differ across business industries?
  2. Is loan status related to borrows' credit scores?
  3. Which Florida region has the highest total loan amount?

AI Disclosure: Used Chat Gpt for python syntax, explanations, and trouble shooting.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder if it doesnt alreayd exist.
os.makedirs("charts", exist_ok=True)

# 1. Data Cleaning Observations:
# 30 missing application items
# 128 missing regions
# 91 missing credits scored 
# Loan Amount and Profit a str intead of int



# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"   # ← your dataset's file
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names to make them easier to reference.
df.columns = df.columns.str.lower().str.replace(" ", "_")
# Convert dollar amounts from text to numbers so caclutions can be preformed

# Remove dollar signs and commas so laon amounts can be analyzed mumerically.

# Remove exstra spaces and standarize captialization so categories are grouped consistently.

# Remove exact duplicate records so loans are not counted twice.

# Convert application_date into a date format.
# Invalide dates become missing values so they can be investigated.

# Save orginial dates so invalide values are indentified.
original_dates = df["application_date"].copy()

# Convert application dates into into datetime format.
df["application_date"] = pd.to_datetime(
    original_dates,
    format="mixed",
    errors="coerce"
)

# Find date that could be converted.
invalid_dates = original_dates[
    df["application_date"].isna() & original_dates.notna()
]

print("\nDate vlaues that could not be converted:")
print(invalid_dates.value_counts())

# Convert loan_amount into mumeric values.
# Remove dollar signs and commas befor conversion.
# Keep negative profit values becasue they represent fiancial losses.
df["loan_amount"] = pd.to_numeric(
    df["loan_amount"].astype(str).str.replace(r"[$,]", "", regex=True), errors="coerce"
)

# Convert Profit into numeric values
# Negative profit represents a fiancial loss, so it is kept
df["profit"] = pd.to_numeric(
    df["profit"].astype(str).str.replace(r"[$,]", "", regex=True), errors="coerce"
)

# Standardize Catergory formatting
# Remove exstra space and standardize captilistion so catergory are grouped consistently. 
df["industry"] = df["industry"].str.strip().str.title()
df["region"] = df["region"].str.strip().str.title()
df["loan_status"] = df["loan_status"].str.strip().str.title()
# Correct industry spelling mistakes so matching industries are grouped together.
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})


# Correct the returaurnt spelling so both entries are grouped together.

df["industry"] = df["industry"].replace({
    "Resturant": "Restaurants"
})
# Check industry names for spelling differences 
print("\nIndustry names:")
print(df["industry"].value_counts())

# Check for duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Remove exact duplicate records so loans aren't counted twice.
df = df.drop_duplicates()

# Check missing values to indetify columns with imcomplete information.

print("\nMissing values after intial cleaning:")
print(df.isnull().sum())

# Check descriptive stastitics to inverstigate unusual value.
# Review numerical summaries to inedntifiy unsual values that may need investigation.
print("\nDescriptive statistics:")
print(df.describe())

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
# Create date-based colummns to make it easier to examin loan application timing.

# Extract the month from the application date
df["month"] = df["application_date"].dt.month

# Extract the quater from the application date.
df["quarter"] = df["application_date"].dt.quarter 

# Extract the year from application date. 
df["year"] = df["application_date"].dt.year

# Catergorize loans based on whether they generated a profit or loss.
df["profit_category"] = pd.NA
df.loc[df["profit"]>0, "profit_category"] = "Profit"
df.loc[df["profit"]<0, "profit_category"] = "Loss"
df.loc[df["profit"]== 0, "profit_category"] = "Break Even"

print("\nDerived columns:")
print(df[["month", "quarter", "year", "profit_category"]].head())




# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────


# Display the number of loans in each status.
print("\nLoans by status:")
print(df["loan_status"].value_counts())

# Display total loan amounts by region.
print("\nTotal loan amounts by region:")
print(
    df.groupby("region")["loan_amount"]
    .sum()
    .sort_values(ascending=False)
)

# Display average profit by industry.
print("\nAverage profit by industry:")
print(
    df.groupby("industry")["profit"]
    .mean()
    .sort_values(ascending=False)
)

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# How does average loan profit differ across business industries?

# Calculate average profit for each industry. 
profit_by_industry = (
    df.groupby("industry")["profit"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage profit by industry:")
print(profit_by_industry)

# Create a bar chart
profit_by_industry.plot(kind= "bar", figsize=(10,6))

plt.title("Average Loan Profit by Industry")
plt.xlabel("Business Industry")
plt.ylabel("Average Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save and display the chart 
plt.savefig("charts/question1_profit_by_industry.png", dpi=150, bbox_inches="tight")
plt.show()


# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Is loan status related to borrows' credit scores?

# Calculate average credit score for loan status.
credit_by_status = (
    df.groupby("loan_status")["credit_score"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage credit score by loan status:")
print(credit_by_status)
# Creat bar chart.
credit_by_status.plot(kind="bar", figsize=(10,6))

plt.title("Average Credit Score by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Average Credit Score")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save and display chart
plt.savefig("charts/question2_credit_by_status.png", dpi=150, bbox_inches="tight")
plt.show()

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which Florida region has the highest total loan amount?

# Calculate total loan amount for each region. 
loan_by_region = (
    df.groupby("region")["loan_amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal loan amount by region:")
print(loan_by_region)

# Create bar chart

loan_by_region.plot(kind="bar", figsize=(10,6))

plt.title("Total Loan Amount by Florida Region")
plt.xlabel("Florida Region")
plt.ylabel("Total Loan Amount ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save and display the chart.
plt.savefig("charts/question3_loan_amount_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
 