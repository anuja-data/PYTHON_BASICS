def login_required(func):
    def wrapper(username, password):
        if username == "admin" and password == "1234":
            return func(username, password)
        else:
            print("Access Denied!")

    return wrapper


@login_required
def dashboard(username, password):
    print("Welcome to Dashboard!")


dashboard("admin", "1234")
dashboard("user", "5678")