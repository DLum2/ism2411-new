#1.The most surprsing thing i found out is that python lists dont store objects inside them its through the memory. 
#2.A python list can help save time in a business situation. For example, with lists of items sold and current item stocked.

# Exercise 1
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# Exercise 2
print(inventory[0])                     # first
print(inventory[-1])                    # last
print(inventory[len(inventory) // 2])   # middle, computed

# Exercise 3
print(inventory[:3])    # first three
print(inventory[-2:])   # last two
print(inventory[::2])   # every other item

# Exercise 4
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

# Exercise 5
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError as e:
    print("TypeError caught:", e)
    print("Tuples are immutable, so coordinates can't be changed by accident.")
print(coords)

# Exercise 6
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
print("Total:", total)
print("Count:", count)
print("Average:", total / count)
print("Best:", max(sales))
print("Worst:", min(sales))

# Exercise 7
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.9, 2))
print(prices)
print(discounted)

# Exercise 8
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for s in sales:
    if s > 300:
        high_sales.append(s)
print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))