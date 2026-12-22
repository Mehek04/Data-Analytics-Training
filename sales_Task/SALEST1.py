
# ==================================================
# DAY 01 - DAILY SALES REGISTER
# Task ID: DA-PY-001
# Date: 22 December 2026
# Topic: Python List Operations
# ==================================================

# 1. STARTER DATA

daily_sales = [
    18500, 22400, 19900, -500,
    31200, 27800, 15600, 21000,
    0, 24500, 19800, 33000,
    29100, 17400
]

categories = [
    "Grocery",
    "Dairy",
    "Snacks",
    "Personal Care",
    "Beverages"
]

# Preserve original data for final verification
original_sales = daily_sales.copy()


# 2. SEPARATE VALID AND INVALID SALES

valid_sales = [
    sale for sale in daily_sales if sale > 0
]

rejected_entries = [
    sale for sale in daily_sales if sale <= 0
]

print("=" * 45)
print("VALID AND REJECTED SALES")
print("=" * 45)

print("Valid Sales:", valid_sales)
print("Rejected Entries:", rejected_entries)


# 3. OVERALL SALES STATISTICS

total_sales = sum(valid_sales)

average_sales = total_sales / len(valid_sales)

best_sale = max(valid_sales)

worst_sale = min(valid_sales)

best_day = daily_sales.index(best_sale) + 1

worst_day = daily_sales.index(worst_sale) + 1

print("\nOVERALL SALES STATISTICS")

print("Total Sales:", total_sales)
print("Average Sales:", round(average_sales, 2))
print("Best Sale:", best_sale)
print("Worst Sale:", worst_sale)
print("Best Sales Day:", best_day)
print("Worst Sales Day:", worst_day)


# 4. WEEK-WISE COMPARISON

week1 = daily_sales[:7]

week2 = daily_sales[7:]

valid_week1 = [
    sale for sale in week1 if sale > 0
]

valid_week2 = [
    sale for sale in week2 if sale > 0
]

week1_total = sum(valid_week1)
week2_total = sum(valid_week2)

week1_average = week1_total / len(valid_week1)
week2_average = week2_total / len(valid_week2)

print("\nWEEK-WISE COMPARISON")

print("Week 1 Valid Days:", len(valid_week1))
print("Week 1 Total:", week1_total)
print("Week 1 Average:", round(week1_average, 2))

print("Week 2 Valid Days:", len(valid_week2))
print("Week 2 Total:", week2_total)
print("Week 2 Average:", round(week2_average, 2))

if week1_total > week2_total:
    print("Week 1 performed better.")

elif week2_total > week1_total:
    print("Week 2 performed better.")

else:
    print("Both weeks performed equally.")


# 5. DAYS BELOW SALES TARGET

target = 20000

below_target = [
    day
    for day, sale in enumerate(daily_sales, start=1)
    if 0 < sale < target
]

print("\nDAYS BELOW TARGET")
print("Target: Rs.", target)
print("Below Target Days:", below_target)


# 6. TOP THREE SALES

top_3_sales = sorted(
    valid_sales,
    reverse=True
)[:3]

print("\nTOP THREE SALES")
print(top_3_sales)


# 7. CATEGORY MODIFICATIONS

categories.append("Bakery")

categories.insert(2, "Frozen")

categories.remove("Snacks")

print("\nUPDATED CATEGORIES")
print(categories)

print("Categories in Reverse:")
print(categories[::-1])


# 8. ADDITIONAL PRACTICE - 5% GROWTH

increased_sales = [
    round(sale * 1.05, 2)
    for sale in valid_sales
]

print("\nSALES AFTER 5% GROWTH")
print(increased_sales)


# 9. SECOND-HIGHEST VALUE WITHOUT max()

highest = float("-inf")
second_highest = float("-inf")

for sale in valid_sales:

    if sale > highest:
        second_highest = highest
        highest = sale

    elif highest > sale > second_highest:
        second_highest = sale

print("\nSECOND-HIGHEST SALE")
print(second_highest)


# 10. LIST METHOD DEMONSTRATION

method_demo = [30, 10, 40, 20]

method_demo.append(50)
method_demo.insert(1, 15)
method_demo.remove(40)

removed_item = method_demo.pop()

print("\nLIST METHOD DEMONSTRATION")
print("After append, insert, remove and pop:")
print(method_demo)
print("Popped item:", removed_item)

method_demo.sort()

print("After sort():", method_demo)

print("Using sorted():", sorted(method_demo, reverse=True))


# 11. FINAL DATA INTEGRITY CHECK

print("\nDATA INTEGRITY CHECK")

if daily_sales == original_sales:
    print("PASS: Original daily_sales is unchanged.")

else:
    print("FAIL: Original daily_sales was modified.")

print("Original Entry Count:", len(daily_sales))
print("Valid Entry Count:", len(valid_sales))
print("Rejected Entry Count:", len(rejected_entries))

print("\nDAY 01 TASK COMPLETED")
