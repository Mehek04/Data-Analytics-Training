
daily_sales = [
    18500, 22400, 19900, -500,
    31200, 27800, 15600, 21000,
    0, 24500, 19800, 33000,
    29100, 17400
]
# Question 1 – Which entries are invalid?
invalid_sales=[sales for sales in daily_sales if sales<=0]
print("Invalid sales:", invalid_sales)
valid_sales=[sales for sales in daily_sales if sales>0]
print("Valid sales:", valid_sales)

# Question 2 – What is the total sales amount?
total_sales=sum(daily_sales)
print("Total sales:", total_sales)

# . Question 3 – What is the average daily sales?
avg=total_sales/len(daily_sales)
print("Average sales:", avg)

# Question 4 – Which day had the highest sales?
highest_sale=max(daily_sales)
print("Highest sale:", highest_sale)

day_high_sale= daily_sales.index(highest_sale)+1
print("Day of highest sale:", day_high_sale)

# Question 5 – Which day had the lowest sales?
lowest_sale=min(daily_sales)
print("Lowest sale:", lowest_sale)

day_low_sale=daily_sales.index(lowest_sale)+1
print("Day of lowest sale:", day_low_sale)

#compare b/w 2 weeks
# Question 6 – Is Week 1 performing better than Week 2?
week1= daily_sales[:7]
week2=daily_sales[7:]
print("Week 1 sales:", week1)
print("Week 2 sales:", week2)

valid_week1=[x for x in week1 if x>0]
valid_week2=[y for y in week2 if y>0]


#total sales
total_week1=sum(valid_week1)
total_week2=sum(valid_week2)
print("Total sales for Week 1:", total_week1)
print("Total sales for Week 2:", total_week2)

avg_week1= total_week1/len(valid_week1)
avg_week2= total_week2/len(valid_week2)
print("Average sales for Week 1:", avg_week1)   
print("Average sales for Week 2:", avg_week2)

# Question 7 – Which days failed to achieve the ₹20,000 target?
below_target=[day for day,sales in enumerate(daily_sales,start=1) if sales<20000 and sales >0]
print("Days with sales below target:",below_target)

# Question 8 – What are the top three sales?
top= sorted(valid_sales, reverse=True)[:3]
print("Top three sales:", top)


# Question 9 – Can you modify product categories?
categories = [
    "Grocery",
    "Dairy",
    "Snacks",
    "Personal Care",
    "Beverages"
]
categories.append("Bakery")
print(categories)
categories.insert(2, "Frozen")
print(categories)
categories.remove("Snacks")
print(categories)
categories.reverse()
print(categories)

