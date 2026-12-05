# # def login():
# #     print("time started")
# #     print("logger added")
# #     print("Before login")
# #     print("login in Done")
# #     print("timer stopped")
# #     print("logger removed")
# #     print("after login")
# # login()

# # def logout():
# #     print("time started")
# #     print("logger added")
# #     print("Before login")
# #     print("logout Done")
# #     print("timer stopped")
# #     print("logger removed")
# #     print("after login")
# # logout()  

# # def Adminlogin():
# #     print("time started")
# #     print("logger added")
# #     print("Before login")
# #     print("login in Done")
# #     print("timer stopped")
# #     print("logger removed")
# #     print("after login")
# # Adminlogin()

# # def demo():
# #     print("I am from Demo")
# # a=12
# # b=demo
# # print("Type of demo=",type(demo))
# # print("Type of b=",type(b))
# # demo()
# # b()

# # pass the funtion as an argument to another function
# def fun1():
#     print("I am from function1")
# #fun()
# def demofun(a):
#     print("I am from demofun")
#     a()
# demofun(fun1)

#return inner function from outer function..
def outer():
    print("Outer is called")
    def innerFunction():
        print("Inner function is called..")
    return innerFunction
a=outer() # if incase a return then it store in variable
a()

#closure
def outer():
    print("Outer is called")
    var="Virat"
    def innerFunction():
        print("Inner function is called..",var)
    return innerFunction
a=outer()
a()

#Decorator
def demo(fun):
    print("Decorator is called...")
    def wrapper():
        print("Before calling your function all task will be performed here..")
        fun()
        print("After calling your function all task will be performed here..")
    return wrapper
@demo
def login():
    print("\n Login is Done\n")

@demo
def logout():
    print("\n Logout is Done\n")

# a=decorator(logi)
# a()
# b=decorator(logout)
# b()
login()
logout()