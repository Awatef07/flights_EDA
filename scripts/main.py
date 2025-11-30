import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "Air Traffic 2024 S.csv")
df = pd.read_csv(file_path)

# Data Cleaning & Preprocessing
df.columns = df.columns.str.strip()

 
def clean_number(x):
    if isinstance(x, str):
        x = x.replace(",", "").replace('"', "").strip()
    return pd.to_numeric(x, errors="coerce")


df["Passengers"] = df["Passengers"].apply(clean_number)
df["Flights"] = df["Flights"].apply(clean_number)

# Descriptive Statistics
print("=== أول 5 صفوف ===")
print(df.head())
print("\n=== معلومات الجدول ===")
print(df.info())

print("\n=== إحصائيات رقمية ===")
print(df.describe())

print("\n=== القيم المفقودة ===")
print(df.isnull().sum())

df["Passengers_per_Flight"] = df["Passengers"] / df["Flights"]
print("\n=== أول 5 صفوف للركاب لكل رحلة ===")
print(df[["Flights", "Passengers", "Passengers_per_Flight"]].head())

#  إنشاء مجلد للرسوم
plots_dir = "../plots"
os.makedirs(plots_dir, exist_ok=True)

# Aggregation & Grouping---Data Visualization
top_dest = df.groupby("Destinations")["Passengers"].sum().sort_values(ascending=False).head(10)
print("\n=== Top 10 Destinations by Passengers ===")
print(top_dest)

plt.figure(figsize=(10,6))
sns.barplot(x=top_dest.values, y=top_dest.index, palette="viridis")
plt.title("Top 10 Most Busy Destinations (Passengers)")
plt.xlabel("Total Passengers")
plt.ylabel("Destination")
plt.tight_layout()
plt.savefig(os.path.join(plots_dir, "top_destinations.png"))
plt.close()

#  ARRIVAL vs DEPARTURE
arrival_departure = df.groupby("Arrival/Departure")["Passengers"].sum()
print("\n=== Passengers by Arrival/Departure ===")
print(arrival_departure)

plt.figure(figsize=(8,4))
arrival_departure.plot(kind='barh', color=['skyblue','orange'])   
plt.title("Passengers by Arrival/Departure")
plt.xlabel("Total Passengers")   
plt.ylabel("Arrival/Departure")   
plt.tight_layout()
plt.savefig(os.path.join(plots_dir, "arrival_departure.png"), dpi=300)
plt.close()

# Domestic vs International

dom_int = df.groupby("DOM/INT")["Passengers"].sum()
print("\n=== Passengers by Domestic/International ===")
print(dom_int)

plt.figure(figsize=(6,4))
dom_int.plot(kind='bar', color=['lightgreen','salmon'])
plt.title("Passengers by Domestic/International")
plt.ylabel("Total Passengers")
plt.tight_layout()
plt.savefig(os.path.join(plots_dir, "dom_int.png"))
plt.close()

#أكثر المطارات ازدحامًا
top_airports = df.groupby("Airport")["Passengers"].sum().sort_values(ascending=False)
print("\n=== Top 10 Airports by Passengers ===")
print(top_airports.head(10))

plt.figure(figsize=(8,4))
top_airports.head(10).plot(kind='bar', color='purple')
plt.title("Top 10 Airports by Passengers")
plt.ylabel("Total Passengers")
plt.tight_layout()
plt.savefig(os.path.join(plots_dir, "top_airports.png"))
plt.close()
