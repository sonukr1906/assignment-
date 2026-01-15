Arranging Clothes in a Luggage Bag for a 7-day trip
# This program packs items to maximize space, accessibility, and protection

def pack_luggage(items):
    luggage = {
        "Bottom": [],     # Heavy items
        "Middle": [],     # Daily and hiking clothes
        "Protected": [],  # Delicate and formal clothes
        "Top": []         # Frequently used accessories
    }

    # Step 1: Categorize items
    for name, activity, weight, delicate in items:
        if weight == "heavy":
            luggage["Bottom"].append(name)
        elif delicate == "yes":
            luggage["Protected"].append(name)
        elif activity == "daily" or activity == "hiking":
            luggage["Middle"].append(name)
        else:
            luggage["Top"].append(name)

    return luggage


# ---------------- MAIN PROGRAM ---------------- #

# Number of items
n = int(input("Enter number of items to pack: "))

items = []

# Input item details
for i in range(n):
    print(f"\nEnter details of item {i + 1}:")
    name = input("Item name: ")
    activity = input("Activity (daily/hiking/formal): ").lower()
    weight = input("Weight (light/heavy): ").lower()
    delicate = input("Is it delicate? (yes/no): ").lower()

    items.append((name, activity, weight, delicate))

# Pack luggage
packed_luggage = pack_luggage(items)

# Output result
print("\n--- Luggage Packing Arrangement ---")
for section in packed_luggage:
    print(f"\n{section} Section:")
    if packed_luggage[section]:
        for item in packed_luggage[section]:
            print("-", item)
    else:
        print("No items")