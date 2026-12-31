def check_login(user,pwd):
    return  user == 'student' and pwd == 'secret123'

# test1: valid login should work
assert check_login('student','secret123') == True

# test2: wrong password should fail
assert check_login('student','wrongpassword') == False

# test3: empty username should fail
assert check_login('','secret123') == False

print("All tests passed!")