# Assignment - Shopping Cart
cart = []
prices = []

while True:
    item = input("Enter item name or type done: ")

    if item.lower() == "done":
        break

    price = float(input("Enter item price: "))

    cart.append(item)
    prices.append(price)

print("================================")
print("        SHOPPING CART")
print("================================")

for i in range(len(cart)):
    print(f"{i + 1}. {cart[i]} - {prices[i]:.2f} BDT")

print("--------------------------------")
print(f"Total Items: {len(cart)}")
print(f"Total Price: {sum(prices):.2f} BDT")

print("Day 05 completed successfully!")