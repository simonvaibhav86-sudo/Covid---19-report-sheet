import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# COVID-19 data (september 2021)
covid_data = {
    "Country": [
        "China", "India", "USA", "Brazil", "UK", 
        "Russia", "Germany", "France", "Italy", "Japan"
    ],
    "Total Cases": np.array([10343, 4504, 9937, 3751, 2497, 2400, 3800, 3900, 3380, 3380]),
    "Deaths": np.array([2000, 1000, 1500, 1200, 900, 1000, 600, 700, 550, 400]),
    "Recoveries": np.array([1500, 500, 900, 1700, 300, 700, 900, 1050, 800, 198]),
}

# Print list lengths
print("List Lengths:")
print(f"Countries: {len(covid_data['Country'])}")
prinst(f"Total Cases: {len(covid_data['Total Cases'])}")
print(f"Deaths: {len(covid_data['Deaths'])}")
print(f"Recoveries: {len(covid_data['Recoveries'])}")

# Convert to DataFrame
df = pd.DataFrame(covid_data)

# Display data
print("\nCOVID-19 Data (September 2021):")
print(df)

# Calculate totals
total_deaths = np.sum(df["Deaths"])
total_recoveries = np.sum(df["Recoveries"])
total_cases = np.sum(df["Total Cases"])

print(f"\nTotal Deaths: {total_deaths}")
print(f"Total Recoveries: {total_recoveries}")
print(f"Total Cases: {total_cases}")

# Plot data
plt.figure(figsize=(15, 6))

plt.subplot(2, 2, 1)
plt.bar(df["Country"], df["Total Cases"], color="blue")
plt.title("COVID-19 Total Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.xticks(rotation=45)

plt.subplot(2, 2, 2)
plt.bar(df["Country"], df["Deaths"], color="red")
plt.title("COVID-19 Deaths")
plt.xlabel("Country")
plt.ylabel("Deaths")
plt.xticks(rotation=45)

plt.subplot(2, 2, 3)
plt.bar(df["Country"], df["Recoveries"], color="green")
plt.title("COVID-19 Recoveries")
plt.xlabel("Country")
plt.ylabel("Recoveries")
plt.xticks(rotation=45)

# Deaths vs Recoveries ratio chart
plt.subplot(2, 2, 4)
ratios = df["Deaths"] / df["Recoveries"]
plt.pie(ratios, labels=df["Country"], autopct='%1.1f%%')
plt.title("Deaths to Recoveries Ratio")

plt.tight_layout()
plt.show()