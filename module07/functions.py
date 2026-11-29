# Disclousure comment I used was "what does this error mean?"
#1. The first bug I spotted was the missing : behind sales, and I found it through the traceback.It shows me that I am strating to learn how to read code but I need an explanation for the other bug. 
#2. apply_discount(price, tier) takes a price and a customer tier and gives the price after the discount was taken off. It returns the discounted price not the amount of the discount. I dont think a collegue could use it without reading the body. 
#3. Ai did help me build my understanding by explaining what went wrong in the code. Then if still got it wrong the ai can help me learn why i got it wrong not just me guessing what is wrong.


# EXERCISE 1
def calculate_tax(price, rate):
    return price * rate

print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")


# EXERCISE 2
def apply_discount(price, tier):
    if tier == "gold":
        return price * (1 - 0.15)
    elif tier == "silver":
        return price * (1 - 0.10)
    elif tier == "bronze":
        return price * (1 - 0.05)
    else:
        return price

print(f"gold:   ${apply_discount(200, 'gold'):.2f}")
print(f"silver: ${apply_discount(200, 'silver'):.2f}")
print(f"bronze: ${apply_discount(200, 'bronze'):.2f}")
print(f"none:   ${apply_discount(200, 'none'):.2f}")


# EXERCISE 3
discounted = apply_discount(200, "gold")
print(f"After gold discount: ${discounted:.2f}")

taxed = discounted + calculate_tax(discounted, 0.07)
print(f"After tax: ${taxed:.2f}")

def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    return discounted + calculate_tax(discounted, tax_rate)

print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')


# EXERCISE 4:
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}") 

# EXCERCISE 5: 
# broken_sales.py fixed
sales = [120, 80, 250, 175, 90]

total = 0
for sale in sales:
    total = sale
print(f"Total: ${total}")

count = 0
for sale in sales:
    count += 1
print(f"Count: {count}")

i = 0
while i < len(sales):
    print(sales[i])
    i += 1

# EXCERISE 6:
# The first print prints the global number (x) which was 100, then the second print says to double x=  999 because it is a different x then the global number. After that the last print, prints 100 because the global x was not changed.