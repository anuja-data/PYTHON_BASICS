class Product:

    # Static variable
    discount = 10

    # Constructor
    def __init__(self, pid=None, pname=None, price=None, quantity=None):

        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

        print("Product object created")

    # Method to display product details
    def ShowBook(self):

        print("Product ID:", self.pid)
        print("Product Name:", self.pname)
        print("Price:", self.price)
        print("Quantity:", self.quantity)

    # Method to apply discount
    def ApplyDiscount(self):

        discount_amount = self.price * Product.discount / 100

        final_price = self.price - discount_amount

        return final_price

    # Destructor
    def __del__(self):

        print("Product object destroyed")


# Creating product object
product1 = Product(101, "Laptop", 50000, 2)

print("\nProduct Details:")
product1.ShowBook()

print("\nDiscount:", Product.discount, "%")

# Applying discount
final_price = product1.ApplyDiscount()

print("Price after discount:", final_price)