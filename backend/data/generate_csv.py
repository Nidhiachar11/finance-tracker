import csv

# Define your CSV filename
filename = "transactions.csv"

# Sample data
data = [
    ["date", "amount"],       # Header
    ["2025-01-01", 200],
    ["2025-01-02", 150],
    ["2025-01-03", 300],
    ["2025-01-04", 100],
    ["2025-01-05", 250],
]

# Write data to CSV
with open(filename, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print(f"CSV file '{filename}' created successfully!")