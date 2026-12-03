import csv

# Step 1: Open the CSV file
with open("materials.csv", "r") as file:

    # Step 2: Read the CSV data
    reader = csv.DictReader(file)

    # Step 3: Display every record
    for row in reader:
        print(row)
