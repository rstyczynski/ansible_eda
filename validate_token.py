#!/usr/bin/env python3
import sys
import jwt
import json
import os

SECRET_KEY = os.getenv("JWT_SECRET", "super_secret_key")

def main():
    if len(sys.argv) != 2:
        print("Usage: validate_token.py <JWT>", file=sys.stderr)
        sys.exit(1)

    token = sys.argv[1]
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        print(json.dumps(decoded))  # Print valid token claims as JSON
        sys.exit(0)
    except jwt.ExpiredSignatureError:
        print("Token expired", file=sys.stderr)
        sys.exit(2)
    except jwt.InvalidTokenError as e:
        print(f"Invalid token: {str(e)}", file=sys.stderr)
        sys.exit(3)

if __name__ == "__main__":
    main()
