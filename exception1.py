def add():
    try:
        a = int(input("enter a no:"))
        return a
    except Exception as e:
        print(e)
        return
    finally:
        print("All are done")
result=add()
print(result)