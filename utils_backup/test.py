from app.utils.hashing import hash_password, verify_password

password = "hello12345"

hashed = hash_password(password)

print("Original password:", password)
print("Hashed password:", hashed)

print("Correct password:", verify_password(password, hashed))
print("Wrong password:", verify_password("wrongpassword", hashed))