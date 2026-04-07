import os
os.system("cls")
print("Welcome to The Non-veg Club Restaurant!")

menu = {
    1: ("Chicken biryani", 250),
    2: ("Chicken fry piece biryani", 150),
    3: ("Chicken dum biryani", 200),
    4: ("Mutton biryani", 400),
    5: ("Prawns biryani", 500)
}

print("Menu:")
for key, value in menu.items():
    print(f"{key}. {value[0]} - Rs.{value[1]}")

items = []
quantities = []

n = 1
i=0
while n==1:
    item_no = int(input(f"Enter item number {i+1}: "))
    if item_no in menu:
        qty = int(input(f"Enter quantity for {menu[item_no][0]}: "))
        items.append(menu[item_no])
        quantities.append(qty)
    else:
        print("Invalid item number, skipping.")
    print("do you want to add any other item \n1.yes \n2.no")
    n=int(input()) 
os.system("cls")
total = 0
print("\nYour Order:")
for i in range(len(items)):
    name, price = items[i]
    qty = quantities[i]
    amount = price * qty
    total += amount
    print(f"{name} x {qty} = Rs.{amount-(amount*0.09)-(amount*0.09)}")

# Calculate taxes
igst = total * 0.09
sgst = total * 0.09
total_with_tax = total + igst + sgst

# Apply discount based on total amount before tax
discount = 0
if total >= 500 and total < 800:
    discount = total * 0.10
elif total  >=800 and total <1000:
    discount = total * 0.20
elif total >= 1000:
    discount = total * 0.30
else :
    print("no discount applied")

total_after_discount = total_with_tax - discount


discount_percent = int(discount / total * 100) if total != 0 else 0
print(f"IGST @9%: Rs.{igst:.2f}")
print(f"SGST @9%: Rs.{sgst:.2f}")
print(f"Grand total: Rs.{total:.2f}")
print(f"Discount Amount: Rs.{discount:.2f}")
print(f"\nNet amount: Rs.{total-discount:.2f}")


print("\nThank you for dining with us!")
