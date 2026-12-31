from fastapi import HTTPException,status
from fastapi  import APIRouter,Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.user import update_user,delete_user
from app.schema.schemas import UserResponse,UpdateUser
from app.api.dependencies import get_current_user


router=APIRouter(prefix="/users", tags=["Users"])

@router.get("/me",response_model=UserResponse)
def read_current_users(curr_user=Depends(get_current_user) ):
    return curr_user

@router.put("/update",response_model=UserResponse)
def update_curr_user(data:UpdateUser,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
        user=update_user(db,current_user,data)
        return user
    
@router.delete("/delete")
def delete_current_user(data=Depends(get_current_user),db:Session=Depends(get_db)):
      return delete_user(db,data)

