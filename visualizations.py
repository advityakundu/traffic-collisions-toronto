# visualizations.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from pathlib import Path

# Visualization setup
sns.set(style="whitegrid", palette="muted")
plt.rcParams["figure.figsize"] = (10, 6)

# Directory setup for saving visuals
output_dir = Path(os.getcwd()) / "outputs" / "visuals"
output_dir.mkdir(parents=True, exist_ok=True)

# Load cleaned data
data_path = Path(os.getcwd()) / "collisions_cleaned.csv"
df = pd.read_csv(data_path)

# Convert OCC_DATE to datetime (safety)
df["OCC_DATE"] = pd.to_datetime(df["OCC_DATE"], errors="coerce")

# --- 1. Collisions per Year ---
yearly = df["OCC_YEAR"].value_counts().sort_index()
plt.figure()
sns.lineplot(x=yearly.index, y=yearly.values, marker="o")
plt.title("Total Collisions per Year in Toronto")
plt.xlabel("Year")
plt.ylabel("Number of Collisions")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_dir / "total_collisions_per_year.png", dpi=300)
plt.show()

# --- 2. Collisions by Hour ---
hourly = df["OCC_HOUR"].value_counts().sort_index()
plt.figure()
sns.barplot(x=hourly.index, y=hourly.values, palette="mako")
plt.title("Collisions per Hour of Day in Toronto")
plt.xlabel("Hour (0–23)")
plt.ylabel("Number of Collisions")
plt.tight_layout()
plt.savefig(output_dir / "collisions_by_hour.png", dpi=300)
plt.show()

# --- 3. Heatmap: Day of Week vs Hour ---
pivot = df.pivot_table(index="OCC_DOW", columns="OCC_HOUR", values="_id", aggfunc="count").fillna(0)
days_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
pivot = pivot.reindex(days_order)
plt.figure(figsize=(14, 6))
sns.heatmap(pivot, cmap="YlGnBu", cbar_kws={"label": "Number of Collisions"})
plt.title("Heatmap: Collisions by Day of Week and Hour")
plt.xlabel("Hour of Day (0–23)")
plt.ylabel("Day of Week")
plt.tight_layout()
plt.savefig(output_dir / "heatmap_collisions.png", dpi=300)
plt.show()

# --- 4. Top 10 Neighbourhoods ---
top_hoods = df["NEIGHBOURHOOD_158"].value_counts().head(10)
plt.figure(figsize=(8, 8))
plt.pie(top_hoods.values, labels=top_hoods.index, autopct="%1.1f%%",
        startangle=140, colors=sns.color_palette("tab10"))
plt.title("Top 10 Neighbourhoods by Collisions")
plt.tight_layout()

plt.savefig(output_dir / "top10_neighbourhoods.png", dpi=300)
plt.show()

print(f"✅ All visualizations saved in: {output_dir}")
