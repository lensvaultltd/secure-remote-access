from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.responses import JSONResponse
import jwt
import requests
import os

app = FastAPI(title="ZTNA Identity Proxy")

SECRET_KEY = os.getenv("JWT_SECRET", "super_secret_ztna_key")
INTERNAL_SERVICE_URL = "http://internal-app:8080"

def verify_jwt(request: Request):
    token = request.headers.get("Authorization")
    if not token:
        raise HTTPException(status_code=401, detail="Missing Authorization Header")
    
    try:
        token = token.split(" ")[1]
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token Expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid Token")

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_request(path: str, request: Request, payload: dict = Depends(verify_jwt)):
    # Enforce RBAC
    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Forbidden: Insufficient privileges")
        
    # Forward the request to the highly isolated internal service
    url = f"{INTERNAL_SERVICE_URL}/{path}"
    
    # Forward headers and body
    headers = {k: v for k, v in request.headers.items() if k.lower() != 'host'}
    body = await request.body()
    
    # Send request
    try:
        response = requests.request(
            method=request.method,
            url=url,
            headers=headers,
            data=body,
            timeout=10
        )
        return JSONResponse(status_code=response.status_code, content=response.json())
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail="Bad Gateway: Internal service unreachable")
