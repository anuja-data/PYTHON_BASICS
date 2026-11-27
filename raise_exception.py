age = int(input("Enter your age: "))

if age < 18:
    raise Exception("You are not eligible!")

else:
    print("You are eligible!")