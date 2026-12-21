from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# Core business KPIs
kpis = pd.DataFrame([{
    "orders": df["order_id"].nunique(),
    "customers": df["customer_id"].nunique(),
    "revenue": round(df["revenue"].sum(), 2),
    "profit": round(df["profit"].sum(), 2),
    "profit_margin_pct": round(df["profit"].sum() / df["revenue"].sum() * 100, 2),
    "average_order_value": round(df["revenue"].sum() / df["order_id"].nunique(), 2),
    "units_sold": int(df["quantity"].sum())
}])
kpis.to_csv(OUT / "kpi_summary.csv", index=False)

monthly = df.groupby("month", as_index=False).agg(
    revenue=("revenue","sum"), profit=("profit","sum"), orders=("order_id","nunique")
)
monthly.to_csv(OUT / "monthly_performance.csv", index=False)

category = df.groupby("category", as_index=False).agg(
    revenue=("revenue","sum"), profit=("profit","sum"), units=("quantity","sum")
).sort_values("revenue", ascending=False)
category.to_csv(OUT / "category_performance.csv", index=False)

region = df.groupby("region", as_index=False).agg(
    revenue=("revenue","sum"), profit=("profit","sum"), orders=("order_id","nunique")
).sort_values("revenue", ascending=False)
region.to_csv(OUT / "regional_performance.csv", index=False)

customer = df.groupby("customer_id", as_index=False).agg(
    orders=("order_id","nunique"), revenue=("revenue","sum"), profit=("profit","sum")
)
customer["customer_tier"] = pd.cut(
    customer["revenue"], bins=[-1, 250, 600, float("inf")],
    labels=["Bronze","Silver","Gold"]
)
customer.to_csv(OUT / "customer_summary.csv", index=False)

# Visuals
plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", label="Revenue")
plt.plot(monthly["month"], monthly["profit"], marker="o", label="Profit")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Revenue and Profit")
plt.xlabel("Month"); plt.ylabel("Amount"); plt.legend(); plt.tight_layout()
plt.savefig(OUT / "monthly_revenue_profit.png", dpi=160); plt.close()

plt.figure(figsize=(8,5))
plt.bar(category["category"], category["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Category"); plt.ylabel("Revenue"); plt.tight_layout()
plt.savefig(OUT / "revenue_by_category.png", dpi=160); plt.close()

plt.figure(figsize=(8,5))
plt.bar(region["region"], region["profit"])
plt.title("Profit by Region")
plt.xlabel("Region"); plt.ylabel("Profit"); plt.tight_layout()
plt.savefig(OUT / "profit_by_region.png", dpi=160); plt.close()

print("Analysis complete. KPI summary:")
print(kpis.to_string(index=False))
print(f"Outputs saved to: {OUT}")
