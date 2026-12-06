try:
    a=int(input("enter a number1:"))
    b=int(input("enter a number2:"))
    print(a//b)
except ZeroDivisionError as z:
    print(z)
except ValueError as v:
    print("enter integer value")
except Exception as e:
    print("Can not divided by zero")
else:
    print("kuch bhi exception nahi aaya toh else block")
finally:
    print("all task are done")