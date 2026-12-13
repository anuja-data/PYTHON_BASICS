class Book:

    # Static variable
    count = 0

    # Constructor
    def __init__(self, bid=None, bname=None, price=None, author=None):

        self.bid = bid
        self.bname = bname
        self.price = price
        self.author = author

        # Increase count whenever object is created
        Book.count = Book.count + 1

        print("Book object created")

    # Method to display book details
    def ShowBook(self):

        print("Book ID:", self.bid)
        print("Book Name:", self.bname)
        print("Price:", self.price)
        print("Author:", self.author)

    # Destructor
    def __del__(self):

        print("Book object destroyed")


# Creating first object
book1 = Book(101, "Python", 500, "John")

print("\nBook 1 Details:")
book1.ShowBook()


# Creating second object
book2 = Book(102, "Java", 600, "James")

print("\nBook 2 Details:")
book2.ShowBook()


# Creating third object
book3 = Book()

print("\nBook 3 Details:")
book3.ShowBook()


# Display number of objects created
print("\nTotal number of objects created:", Book.count)