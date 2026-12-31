from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from app.schema.schemas import CreateTask, UpdateTask
from app.model.task import Task
from app.model.project import Project
from app.model.user import User
from app.services.project import get_pro_by_id
def get_current_task_title(db:Session,title:str):
    return db.query(Task).filter(Task.title==title).first()

def get_current_task_id(db:Session,task_id:int):
    return db.query(Task).filter(Task.task_id==task_id).first()


def get_all_task_in_currnt_project(db:Session,project_id:int):
    if not get_pro_by_id(db,project_id):
        raise HTTPException(404,"This Project not found")
    all_tasks=db.query(Task).filter(Task.project_id == project_id).all()
    return all_tasks

def create_task(db:Session,task_in:CreateTask,project_id:int,user_id:int):
    curr_project=get_pro_by_id(db,project_id)
    if not curr_project:
        raise HTTPException(status.HTTP_404_NOT_FOUND,detail="This Project not found")
    
    task=Task(
        title=task_in.title,
        description=task_in.t_desc,
        status=task_in.status,
        project_id=curr_project.project_id,
        created_by=user_id  
    )
    db.add(task)
    db.commit()
    return task


def get_editable_task(db:Session,task_id:int,user:User):
    task=get_current_task_id(db,task_id)
    if not task:
        raise HTTPException(404,"Task not found")
    if task.created_by!=user.user_id and user.role not in ["maneger","teamlead"]:
        raise HTTPException(403,"You cannot change this task")
    return task


def update_task(db:Session,task_in:UpdateTask,task_id:int,user:User):
    task=get_editable_task(db,task_id,user)
    data=task_in.model_dump(exclude_unset=True, exclude_none=True)
    if "t_desc" in data:
        data["description"]=data.pop("t_desc")
    for key,value in data.items():
        setattr(task,key,value)
    db.commit()


def delete_task(db:Session,task_id:int,user:User):
    db.delete(get_editable_task(db,task_id,user))
    db.commit()
