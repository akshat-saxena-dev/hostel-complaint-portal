import bcrypt

password = "1234"

hashed_password = bcrypt.hashpw(
    password.encode(),
    bcrypt.gensalt()
)

print(hashed_password)

is_correct = bcrypt.checkpw(
    password.encode(),
    hashed_password
)

print(is_correct)