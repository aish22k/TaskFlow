from fastapi import HTTPException,status
from fastapi  import APIRouter,Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.user import create_user,get_user_by_email
from app.schema.schemas import LoginUser,CreateUser,UserResponse
from app.api.dependencies import get_current_user
from app.core.security import verify_password,Create_access_tocken
from app.core.logging import logger
router=APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/Register",response_model=UserResponse)
def Register(user_in:CreateUser,db:Session=Depends(get_db)):
    exist_user_check=get_user_by_email(db,email=user_in.email)

    if exist_user_check :
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="User is exist")
        logger.error(f"")
        
    user=create_user(db,user_in)
    logger.info("User created ")
    return user
    

@router.post("/login")
def login(user_in:LoginUser,db:Session=Depends(get_db)):
    check_user=get_user_by_email(db,email=user_in.email)

    if not check_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="user email is Invalid")
    
    if not verify_password(user_in.Password,check_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Password")
    
    token= Create_access_tocken(user_in.email)

    return{
        "token":token,
        "result": "login Succesful" 
    }
