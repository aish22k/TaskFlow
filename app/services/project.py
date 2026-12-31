from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from app.schema.schemas import CreateProject
from app.model.project import Project
from app.model.task import Task
from app.model.user import User
from app.schema.schemas import UpdateProject

def get_pro_by_name(db:Session, pro_name:str):
    return db.query(Project).filter(Project.project_name==pro_name).first()

def get_pro_by_id(db:Session, pro_id:int):
    return db.query(Project).filter(Project.project_id==pro_id).first()

def get_all_project_list(db:Session):
    projects=db.query(Project).all()
    return projects

def create_project(db:Session ,pro_in:CreateProject ,user:User):
    project_e=get_pro_by_name(db,pro_in.project_name)

    if (project_e) :
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST ,detail="this project alredy exist")
   
    project=Project(
        project_name=pro_in.project_name,
        p_description=pro_in.p_description,
        owner_id=user.user_id
    )
    
    
    db.add(project)
    db.commit()
    return project

def update_projct(db:Session,pro_up:UpdateProject,project_id:int):
    curr_pro=get_pro_by_id(db,project_id)
    if not curr_pro:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="This project not exist")
    
    updeted_pro=pro_up.model_dump(exclude_unset=True, exclude_none=True)

    if "project_name" in updeted_pro:
        other=get_pro_by_name(db,updeted_pro["project_name"])
        if other and other.project_id!=project_id:
            raise HTTPException(400,"this project already exists")

    for key, value in updeted_pro.items():
        setattr(curr_pro,key,value)

    db.commit()
    db.refresh(curr_pro)
    #return updeted_pro


def delete_project(db:Session,project_id:int):
    pro_to_del=get_pro_by_id(db,project_id)
    if not pro_to_del:
        raise HTTPException(status_code=404, detail="Project not found")
    db.query(Task).filter(Task.project_id==project_id).delete()
    db.delete(pro_to_del)
    db.commit()
   # return pro_to_del


