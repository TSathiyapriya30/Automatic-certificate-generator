
##
##print("\n✅ All certificates generated successfully!")
import pandas as pd
import os

# File path for the Excel sheet
file_path = "certificate_data.xlsx"

# Check if file exists
if os.path.exists(file_path):
    # Load existing data
    df = pd.read_excel(file_path)
else:
    # Create new DataFrame with headers
    df = pd.DataFrame(columns=["Name", "Course", "Date"])

# Input new data
name = input("Enter Name: ")
course = input("Enter Course: ")
date = input("Enter Date (dd-mm-yyyy): ")

# Append the new row
new_data = {"Name": name, "Course": course, "Date": date}
df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)

# Save back to Excel
df.to_excel(file_path, index=False)
print("✅ Data saved to", file_path)
