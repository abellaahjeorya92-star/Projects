# Barangay Visitor Log

# Step 1: Create an empty list
visitors = []

while True:
    # Step 2: Ask for visitor name
    name = input("Enter visitor name: ")

    # Step 3: Ask for visitor purpose
    purpose = input("Enter visitor purpose: ")

    # Step 4: Save the information into the visitors list
    visitors.append([name, purpose])

    # Step 5: Ask if another visitor will be added
    another = input("Add another visitor? (yes/no): ").lower()

    # Step 6: If NO, stop the loop
    if another != "yes":
        break

# Step 7: Display all recorded visitors
print("\n--- BARANGAY VISITOR LOG ---")
for i, visitor in enumerate(visitors, start=1):
    print(f"{i}. Name: {visitor[0]} | Purpose: {visitor[1]}")

# Step 8: Display the total number of visitors
print("\nTotal visitors recorded:", len(visitors))