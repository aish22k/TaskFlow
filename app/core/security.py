from passlib.context import CryptContext
from jose import jwt
from typing import Optional
from datetime import datetime,timedelta
from app.core.config import  setting
from fastapi import HTTPException,status
from fastapi.security import OAuth2PasswordBearer
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")


def verify_password(plain_password:str, hashed_password:str):
    return pwd_context.verify(plain_password,hashed_password)

def hash_password(password:str):
    return pwd_context.hash(password)


def Create_access_tocken(subject:str,expire_delta:Optional[timedelta]=None):
    
    if expire_delta:
        expire=datetime.utcnow()+expire_delta
    else:
        expire=datetime.utcnow()+timedelta(minutes=setting.ACCESS_TOKEN_EXPIRY_MINUTES)
 

    payload={
        "sub":subject,
        "exp":expire,
     }
    
    encoded_jwt=jwt.encode(
        payload,
        setting.JWT_SECURITY_KEY,
        algorithm=setting.JWT_ALGORITHM
    )
    return encoded_jwt 

from jose import JWTError, jwt
from fastapi import HTTPException, status

def decode_access_token(token: str) -> str:
    try:
        payload = jwt.decode(
            token,
            setting.JWT_SECURITY_KEY,
            algorithms=[setting.JWT_ALGORITHM]
        )

        subject: str | None = payload.get("sub")

        if subject is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing subject"
            )

        return subject

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
