import threading

# Create Order class
class Order:

    def __init__(self, order_id, product_name, quantity, available_stock):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.available_stock = available_stock

    # Place order method
    def place_order(self):
        print("\n----- Order Processing -----")

        if not self.order_id.isdigit():
            raise ValueError("Invalid Order ID")

        if self.quantity <= 0:
            raise ValueError("Quantity should be greater than zero")

        if self.quantity > self.available_stock:
            raise ValueError("Ordered quantity is greater than available stock")

        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity Ordered:", self.quantity)
        print("Order placed successfully!")

    # Update stock method
    def update_stock(self):
        self.available_stock -= self.quantity

        print("\n----- Stock Update -----")
        print("Updated Available Stock:", self.available_stock)

    # Display order method
    def display_order(self):
        print("\n----- Order Details -----")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.available_stock)


try:
    # Accept order details
    order_id = input("Enter Order ID: ")

    product_name = input("Enter Product Name: ")

    quantity = int(input("Enter Quantity: "))

    available_stock = int(input("Enter Available Stock: "))

    # Create object
    obj = Order(order_id, product_name, quantity, available_stock)

    # Create threads
    t1 = threading.Thread(target=obj.place_order)

    t2 = threading.Thread(target=obj.update_stock)

    # Start order processing thread
    t1.start()
    t1.join()

    # Start stock update thread only after successful order
    if t1.is_alive() == False:
        if obj.quantity > 0 and obj.quantity <= available_stock and order_id.isdigit():
            t2.start()
            t2.join()

            obj.display_order()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Invalid Input Type")