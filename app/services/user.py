
from fastapi import HTTPException
from app.model.user import User
from app.model.project import Project
from app.model.task import Task
from app.schema.schemas import CreateUser,UpdateUser
from sqlalchemy.orm import Session
from app.core.security import hash_password

def get_user_by_id(db:Session,id:int):
    return db.query(User).filter(id==User.user_id).first()

def get_user_by_email(db:Session,email:str):
    return db.query(User).filter(User.email==email).first()

def create_user(db:Session,User_in:CreateUser):
    u_pass=hash_password(User_in.password)
    user=User(
        email=User_in.email,
        name=User_in.name,
        hashed_password=u_pass
    )

    db.add(user)
    db.commit()
    return user

def update_user(db:Session,db_user:User,User_up:UpdateUser):
    data=User_up.model_dump(exclude_unset=True, exclude_none=True)
    if "email" in data:
        other=get_user_by_email(db,data["email"])
        if other and other.user_id!=db_user.user_id:
            raise HTTPException(400,"Email already in use")
    if "password" in data:
        data["hashed_password"]=hash_password(data.pop("password"))
    for key,value in data.items():
        setattr(db_user,key,value)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db:Session,user:User):
    # db.delete(user)
    # db.commit()
    # user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")

    if db.query(Project).filter(Project.owner_id==user.user_id).first() or db.query(Task).filter(Task.created_by==user.user_id).first():
        raise HTTPException(409,"Delete your projects and tasks first")

    db.delete(user)
    db.commit()
    return {"msg": "User deleted"}

    

