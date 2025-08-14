import pandas as pd
import matplotlib.pyplot as plt

# --- Load the dataset with encoding fix ---
df = pd.read_csv("data/stores_sales_forecasting.csv", encoding="latin1")

# --- Clean dates and sort ---
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=False, errors="coerce")
df["Ship Date"]  = pd.to_datetime(df["Ship Date"],  dayfirst=False, errors="coerce")
df = df.sort_values("Order Date").reset_index(drop=True)

# --- Ensure Sales is numeric ---
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce").fillna(0)

# --- Build monthly sales series ---
monthly = (
    df
    .set_index("Order Date")
    .resample("ME")["Sales"]
    .sum()
    .rename("monthly_sales")
    .to_frame()
    .reset_index()
)

# Save monthly sales to CSV for later dashboarding
monthly.to_csv("data/monthly_sales.csv", index=False)

# --- Quick sanity checks ---
print("\nMin/Max Order Date:", df["Order Date"].min(), "→", df["Order Date"].max())
print("\nMonthly sales (first 5):")
print(monthly.head())
print("\nMonthly sales (last 5):")
print(monthly.tail())

# --- Plot monthly sales trend ---
plt.figure(figsize=(12, 6))
plt.plot(monthly["Order Date"], monthly["monthly_sales"], marker="o")
plt.title("Monthly Sales Trend", fontsize=16)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Sales", fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.show()
