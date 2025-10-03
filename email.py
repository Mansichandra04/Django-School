import re

def is_valid(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

email = input("Enter email: ")
print("✅ Valid" if is_valid(email) else "❌ Invalid")
