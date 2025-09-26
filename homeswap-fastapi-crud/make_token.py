import jwt, time

token = jwt.encode(
    {"sub": "demo-user-id", "iat": int(time.time())},
    "dev-secret",
    algorithm="HS256"
)
print(token)
