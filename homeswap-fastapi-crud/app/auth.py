import os
import jwt
from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")
JWT_ALG = os.getenv("JWT_ALG", "HS256")


class JWTBearer(HTTPBearer):
    async def __call__(self, request: Request):
        creds: HTTPAuthorizationCredentials = await super().__call__(request)
        if not creds or creds.scheme.lower() != "bearer":
            raise HTTPException(status_code=403, detail="Invalid authentication scheme")
        token = creds.credentials
        try:
            payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
            # keep for convenience
            request.state.user_id = payload.get("sub")
            return payload  # <- routes/deps will receive a dict
        except jwt.PyJWTError:
            raise HTTPException(status_code=401, detail="Invalid or expired token")
