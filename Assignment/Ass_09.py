# Assignment - Product class
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

    def show_product(self):
        print("Product Details")
        print("----------------")
        print(f"Name     : {self.name}")
        print(f"Price    : {self.price:.2f} BDT")
        print(f"Quantity : {self.quantity}")
        print(f"Total    : {self.total_price():.2f} BDT")


product_name = input("Enter product name: ")
product_price = float(input("Enter product price: "))
product_quantity = int(input("Enter product quantity: "))

product = Product(product_name, product_price, product_quantity)
product.show_product()

print("OOP Fundamentals completed successfully!")