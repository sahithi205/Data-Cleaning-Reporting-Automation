import pandas as pd
import matplotlib.pyplot as plt
import os

# --------------------------------
# CREATE OUTPUT FOLDER
# --------------------------------

os.makedirs("output", exist_ok=True)

# --------------------------------
# LOAD DATASET
# --------------------------------

# Using latin1 encoding to avoid UnicodeDecodeError
data = pd.read_csv("data/raw_data.csv", encoding='latin1')

print("Original Data:")
print(data.head())

# --------------------------------
# DATA CLEANING
# --------------------------------

# Remove duplicate rows
data = data.drop_duplicates()

# Get numeric columns
numeric_cols = data.select_dtypes(include='number').columns

# Fill missing numeric values with mean
for col in numeric_cols:
    data[col] = data[col].fillna(data[col].mean())

# Get categorical columns
categorical_cols = data.select_dtypes(include='object').columns

# Fill missing categorical values with mode
for col in categorical_cols:
    data[col] = data[col].mode()[0]

# Standardize text columns
for col in categorical_cols:
    data[col] = data[col].astype(str).str.strip().str.title()

# --------------------------------
# SAVE CLEANED DATA
# --------------------------------

data.to_csv("output/cleaned_data.csv", index=False)

print("\nCleaned data saved successfully!")

# --------------------------------
# GENERATE SUMMARY REPORT
# --------------------------------

summary = data.describe(include='all')

with open("output/summary_report.txt", "w") as f:
    f.write("DATA CLEANING & REPORTING SUMMARY\n")
    f.write("=" * 40)
    f.write("\n\n")
    f.write(str(summary))

print("Summary report generated!")

# --------------------------------
# CREATE VISUALIZATION
# --------------------------------

# Change this column if needed
chart_column = 'Sales'

if chart_column in data.columns:

    plt.figure(figsize=(8, 5))

    data[chart_column].plot(kind='hist', bins=20)

    plt.title(f"{chart_column} Distribution")
    plt.xlabel(chart_column)
    plt.ylabel("Frequency")

    plt.savefig("output/data_chart.png")

    plt.close()

    print(f"Chart created for column: {chart_column}")

else:
    print(f"{chart_column} column not found in dataset.")

# --------------------------------
# FINAL SUCCESS MESSAGE
# --------------------------------

print("\nProject Completed Successfully!")

print("\nGenerated Files:")
print("1. cleaned_data.csv")
print("2. summary_report.txt")
print("3. data_chart.png")