def check_login(username, password):
    if username == "admin" and password == "password123":
        return True
    else:
        return False

print(check_login("admin", "password123"))  # Output: True
print(check_login("user", "wrongpassword"))  # Output: False