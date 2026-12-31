from sqlalchemy.orm import Session

from fastapi import Depends, HTTPException, status
from  fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import decode_access_token
from app.services.user import get_user_by_email
from app.schema.enumSchemas import UserRole
from app.model.user import User
from app.model.project_member import ProMember

bearer=HTTPBearer()

def get_current_user(
    creden:HTTPAuthorizationCredentials= Depends(bearer),
    db: Session = Depends(get_db),
):
    token=creden.credentials
    email=decode_access_token(token)
    
    user=get_user_by_email(db,email)
   
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid User")

    return user



# Only owner
def require_owner(user: User = Depends(get_current_user)):
    if user.role != "maneger":
        raise HTTPException(403, "Only owners allowed")
    return user

# Admin or Owner
def require_admin_or_owner(user: User = Depends(get_current_user)):
    if user.role not in ["maneger", "teamlead"]:
        raise HTTPException(403, "Only admin or owner allowed")
    return user

# Member of project
# def require_project_member(
#     project_id: int,
#     db: Session = Depends(get_db),
#     user: User = Depends(get_current_user)
# ):
#     member = db.query(ProMember).filter_by(project_id=project_id, user_id=user.id).first()
#     if not member:
#         raise HTTPException(403, "You are not a member of this project")
#     return member