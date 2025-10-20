#!/bin/bash

source venv/bin/activate

curl -X POST http://localhost:5050/   -H "X-Auth-Token: $(python make_token.py 5)"   -H "Content-Type: application/json"   -d '{"hello": "world"}'

token='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ3ZWJob29rLXVzZXIiLCJleHAiOjE3NDk2NjUwNzUsImlhdCI6MTc0OTY2NDc3NX0.bJl-oy50UMSV3D94f_iDAgqBGwR3UtL9_bZVy3hxbyE'
curl -X POST http://localhost:5050/   -H "X-Auth-Token: $token"   -H "Content-Type: application/json"   -d '{"hello": "world"}'

