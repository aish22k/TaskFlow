from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.services.task import create_task,update_task,delete_task,get_all_task_in_currnt_project
from app.schema.schemas import CreateTask,UpdateTask
from app.db.session import get_db
from app.api.dependencies import get_current_user,require_admin_or_owner
router = APIRouter(prefix="/task", tags=["tasks"])

@router.get("/project/{project_id}")
def get_all_tasks(project_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return get_all_task_in_currnt_project(db,project_id)

@router.post("/project/{project_id}")
def create_tasks(project_id:int,task_in:CreateTask,db:Session=Depends(get_db),
                 current_user=Depends(get_current_user)):
    id=current_user.user_id
    created_task=create_task(db,task_in,project_id,id)
    return "Task created successfully"

@router.put("/{task_id}")
def update_tasks(task_id:int, task_in:UpdateTask,db:Session=Depends(get_db),
                 curr_user=Depends(get_current_user)):
    up_task=update_task(db,task_in,task_id,curr_user)
    return "task updated successfully"

@router.delete("/{task_id}")
def delete_tasks(task_id:int,db:Session=Depends(get_db),curr_user=Depends(get_current_user)):
    del_task=delete_task(db,task_id,curr_user)
    return "deleted successfully"