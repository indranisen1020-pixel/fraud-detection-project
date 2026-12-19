import pandas as pd
import matplotlib.pyplot as plt

# Connect to the transaction data
# For now, create a small analysis dataset
data = {
    "Transaction": ["T1", "T2", "T3", "T4", "T5"],
    "Amount": [1500, 25000, 500, 45000, 2200],
    "is_fraud": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

# # Count genuine and fraudulent transactions
# print("Fraud Analysis")
# print(df["is_fraud"].value_counts())

# # Display fraud percentage
# fraud_percentage = (df["is_fraud"].mean()) * 100
# print("Fraud Percentage:", fraud_percentage)

# # Create a chart
# df["is_fraud"].value_counts().plot(
#     kind="bar",
#     title="Genuine vs Fraud Transactions"
# )

# plt.xlabel("Transaction Type (0=Genuine, 1=Fraud)")
# plt.ylabel("Number of Transactions")
# plt.tight_layout()
# plt.show()

# Additional Fraud Analysis

print("\n===== FRAUDLENS REPORT =====")

total_transactions = len(df)

fraud_transactions = df["is_fraud"].sum()

genuine_transactions = total_transactions - fraud_transactions

print("Total Transactions:", total_transactions)

print("Fraud Transactions:", fraud_transactions)

print("Genuine Transactions:", genuine_transactions)

fraud_percentage = (fraud_transactions / total_transactions) * 100

print("Fraud Percentage:", fraud_percentage, "%")

# print("\nFraud Transactions by Merchant:")

# print(
#     df[df["is_fraud"] == 1]["merchant"].value_counts()
# )
fraud_counts = df["is_fraud"].value_counts()

fraud_counts.plot(
    kind="bar",
    color=["green", "red"],
    title="Genuine vs Fraud Transactions"
)

plt.xlabel("Transaction Type (0=Genuine, 1=Fraud)")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.show()
print("\nTransaction Amount Analysis:")
print(df["Amount"].describe())
print("\nFraudulent Transaction Details:")
print(df[df["is_fraud"] == 1])
print("\nGenuine Transaction Details:")
print(df[df["is_fraud"] == 0])
report = df[df["is_fraud"] == 1]

report.to_csv("fraud_report.csv", index=False)

print("\nFraud report saved successfully!")