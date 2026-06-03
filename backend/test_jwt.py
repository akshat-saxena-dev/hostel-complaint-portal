from jose import jwt

SECRET_KEY = "my-super-secret-key"

ALGORITHM = "HS256"

token = jwt.encode(
    {
        "username": "akshat",
        "role": "student"
    },
    SECRET_KEY,
    algorithm=ALGORITHM
)

print("TOKEN:")
print(token)

decoded = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)

print("\nDECODED:")
print(decoded)