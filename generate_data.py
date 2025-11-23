import json
import csv
import random
from faker import Faker

fake = Faker()

# CONFIG
HR_DB = "employees.json"
SALES_DB = "sales_legacy.csv"

employees = []
sales_records = []

# Generate 35 Fake Employees
for i in range(1, 36):
    profile = fake.profile()
    first_name = profile['name'].split(" ")[0]
    last_name = profile['name'].split(" ")[-1]
    email = f"{first_name.lower()}.{last_name.lower()}@futurecorp.com"
    
    emp_record = {
        "id": i,
        "name": profile['name'],
        "email": email,
        "department": random.choice(["Sales", "HR", "Engineering", "Legal"]),
        "salary": random.randint(60, 190) * 1000,
        "address": fake.address().replace("\n", ", "),
        "nid": fake.ssn(),  # Simulating NID
        "phone": fake.phone_number(),
        "is_anonymized": False
    }
    employees.append(emp_record)

    # 30% chance they are in the Legacy Sales System
    if random.random() > 0.7:
        sales_records.append([i, email, profile['name'], random.randint(5000, 90000), "Active"])

# FORCE ADD JANE DOE (The Target)
jane_email = "jane.doe@futurecorp.com"
employees.append({
    "id": 99,
    "name": "Jane Doe",
    "email": jane_email,
    "department": "Sales",
    "salary": 165000,
    "address": "123 Cyber Avenue, Silicon Valley, CA",
    "nid": "999-00-1234",
    "phone": "+1-555-0199",
    "is_anonymized": False
})
sales_records.append([99, jane_email, "Jane Doe", 945000, "Active"])

# Save Files
with open(HR_DB, "w") as f:
    json.dump(employees, f, indent=4)

with open(SALES_DB, "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Email", "Name", "Total_Sales", "Status"])
    writer.writerows(sales_records)

print("✅ Enterprise Data Generated with Addresses & NIDs.")