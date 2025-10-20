import jwt
import datetime
import sys

SECRET_KEY = "super_secret_key"
minutes = int(sys.argv[1]) if len(sys.argv) > 1 else 5

now = datetime.datetime.now(datetime.UTC)

payload = {
    "sub": "webhook-user",
    "exp": now + datetime.timedelta(minutes=minutes),
    "iat": now
}

token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
print(token)
