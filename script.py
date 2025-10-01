import random
import string
def generate_password():
    letters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(letters) for i in range(legnth))
    return password
legnth = int(input("Enter the length of the password: "))
print("Generated password: " + generate_password())
