
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned data
df = pd.read_csv("data/clean/orders_clean.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Create charts folder
os.makedirs("outputs/charts", exist_ok=True)

# 1. Orders by City
city_orders = df["city"].value_counts()

plt.figure(figsize=(9, 5))
city_orders.plot(kind="bar")
plt.title("Orders by City")
plt.xlabel("City")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/orders_by_city.png")
plt.close()

# 2. Orders by Category
category_orders = df["category"].value_counts()

plt.figure(figsize=(9, 5))
category_orders.plot(kind="bar")
plt.title("Orders by Category")
plt.xlabel("Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/orders_by_category.png")
plt.close()

# 3. Payment Methods
payment_orders = df["payment"].value_counts()

plt.figure(figsize=(8, 5))
payment_orders.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/charts/payment_methods.png")
plt.close()

# Generate findings
total_orders = len(df)
top_city = city_orders.idxmax()
top_category = category_orders.idxmax()
top_payment = payment_orders.idxmax()

findings = f"""
SHOPLANE DATA ANALYSIS FINDINGS

Total Orders: {total_orders}

1. City with the highest number of orders: {top_city}
   Number of orders: {city_orders.max()}

2. Most popular product category: {top_category}
   Number of orders: {category_orders.max()}

3. Most used payment method: {top_payment}
   Number of orders: {payment_orders.max()}
"""

with open("outputs/findings.txt", "w") as file:
    file.write(findings)

print("ANALYSIS COMPLETED!")
print("3 charts saved in outputs/charts/")
print("Findings saved in outputs/findings.txt")
print(findings)
