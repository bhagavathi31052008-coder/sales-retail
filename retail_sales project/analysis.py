import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sales_data.csv")

print(data.head())

print("\nTotal Sales:", data["Sales"].sum())
print("Average Sales:", data["Sales"].mean())

plt.plot(data["Month"], data["Sales"])
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()