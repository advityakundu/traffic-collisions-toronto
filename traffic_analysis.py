import pandas as pd

# Load the data
df = pd.read_csv('toronto_traffic_collisions_4326.csv')
print(df.head())
df.info()
df.columns

#convert OCC_DATE to datetime
df['OCC_DATE'] = pd.to_datetime(df['OCC_DATE'], unit='ms')

#convert injury types to numeric
collision_cols = ['INJURY_COLLISIONS', 'FTR_COLLISIONS', 'PD_COLLISIONS', 'AUTOMOBILE', 'MOTORCYCLE', 'PASSENGER', 'BICYCLE', 'PEDESTRIAN']
for col in collision_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

#Drop duplicates
df.drop_duplicates(inplace=True)

# Collisions per year
print(df['OCC_YEAR'].value_counts().sort_index())

# Top 5 neighborhoods
print(df['NEIGHBOURHOOD_158'].value_counts().head(5))

# Peak collision hour
print(df['OCC_HOUR'].value_counts().sort_index())


#Day of the week vs Hour Heatmap
pivot = df.pivot_table(index='OCC_DOW', columns='OCC_HOUR', values='_id', aggfunc='count').fillna(0)

# Reorder days of the week
days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
pivot = pivot.reindex(days_order)

#dropping rows with missing values to plot data on maps later:
df = df[df['NEIGHBOURHOOD_158'].notnull()]
df['OCC_DOW'] = pd.Categorical(df['OCC_DOW'],
                                categories=days_order,
                                ordered=True)

# --- Export cleaned data for visualizations ---
import os
output_path = os.path.join(os.getcwd(), "collisions_cleaned.csv")
df.to_csv(output_path, index=False)
print(f"Cleaned dataset exported successfully to: {output_path}")
