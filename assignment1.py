# Arranging Clothes in an Almirah

def arrange_almirah(clothes, n):
    # Step 1: Group clothes by category
    category_dict = {}

    for name, category, frequency in clothes:
        if category not in category_dict:
            category_dict[category] = []
        category_dict[category].append((name, frequency))

    # Step 2: Calculate average frequency of each category
    category_priority = []
    for category in category_dict:
        total = 0
        count = 0
        for item in category_dict[category]:
            total += item[1]
            count += 1
        avg_freq = total / count
        category_priority.append((category, avg_freq))

    # Step 3: Sort categories by frequency (descending)
    category_priority.sort(key=lambda x: x[1], reverse=True)

    # Step 4: Arrange shelves
    shelves = {}
    shelf_no = 1

    for category, _ in category_priority:
        # Sort clothes inside category
        category_dict[category].sort(key=lambda x: x[1], reverse=True)

        if shelf_no <= n:
            shelves[shelf_no] = {
                "Category": category,
                "Clothes": [item[0] for item in category_dict[category]]
            }
            shelf_no += 1

    return shelves


# ---------------- MAIN PROGRAM ---------------- #

# Input number of shelves
n = int(input("Enter number of shelves: "))

# Input number of clothes
m = int(input("Enter number of clothes: "))

clothes = []

# Input clothes details
for i in range(m):
    print(f"\nEnter details of cloth {i+1}:")
    name = input("Name: ")
    category = input("Category (Casual/Formal/etc): ")
    frequency = int(input("Frequency of use (1-10): "))
    clothes.append((name, category, frequency))

# Arrange clothes
result = arrange_almirah(clothes, n)

# Output
print("\n--- Almirah Arrangement ---")
for shelf in result:
    print(f"Shelf {shelf}:")
    print(" Category:", result[shelf]["Category"])
    print(" Clothes:", ", ".join(result[shelf]["Clothes"]))