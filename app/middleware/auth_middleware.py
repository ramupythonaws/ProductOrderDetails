from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
from app.auth.auth_handler import decode_token  # your own decode function

EXEMPT_PATHS = ["/api/v1/auth/login", "/api/v1/auth/register", "/docs", "/openapi.json"]

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path in EXEMPT_PATHS:
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing or invalid token")

        token = auth_header.split(" ")[1]
        try:
            user = decode_token(token)
            request.state.user = user  # optional: attach user to request state
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid token")

        return await call_next(request)
