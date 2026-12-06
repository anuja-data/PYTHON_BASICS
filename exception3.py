try:
    a=int(input("enter the no1"))
    b=int(input("enter the no2"))
    if b==0:
        raise Exception("bhai no paper ")
    else:
        print(a//b)
except Exception as e:
    print(e)