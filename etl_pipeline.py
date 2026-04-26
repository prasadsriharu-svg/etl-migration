import pandas as pd

# Step 1: Extract (simulate SQL/CSV source)
df = pd.read_csv("source_data.csv")

print("Raw Data:")
print(df)

# Step 2: Transform (cleaning + enrichment)
df["Sales_Category"] = df["Sales"].apply(lambda x: "High" if x > 200 else "Low")

# Step 3: Load (simulate writing to Blob/ADLS)
df.to_csv("transformed_data.csv", index=False)
print("\nTransformed data written to 'transformed_data.csv'")

# Step 4: Analysis (simulate Power BI summary)
summary = df.groupby("Sales_Category")["Sales"].sum()
print("\nSales Summary by Category:")
print(summary)
