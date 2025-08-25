from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from app.core.security import SECRET_KEY, ALGORITHM
from app.db.models import Users
from app.db.database import get_session
from sqlmodel import Session, select

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_session)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Invalid token",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username: str = payload.get("sub")
#         if username is None:
#             raise credentials_exception

#         user = db.exec(select(Users).where(Users.username == username)).first()
#         if user is None:
#             raise credentials_exception

#         return user
#     except JWTError:
#         raise credentials_exception


from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlmodel import Session, select

from app.db.models import Users
from app.db.database import get_session
from app.core.security import SECRET_KEY, ALGORITHM

security = HTTPBearer()  # ✅ use HTTPBearer instead of OAuth2

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_session)
) -> Users:
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        user = db.exec(select(Users).where(Users.username == username)).first()
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")

        return user

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return payload  # or return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
