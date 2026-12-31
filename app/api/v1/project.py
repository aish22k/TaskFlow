from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.services.project import create_project,update_projct,get_all_project_list,delete_project
from app.schema.schemas import CreateProject,ProjectResponce,UpdateProject
from app.db.session import get_db
from app.api.dependencies import get_current_user,require_owner,require_admin_or_owner
router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/projects")
def get_all_projects(db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    return get_all_project_list(db)

@router.post("/createproject",response_model=ProjectResponce)
def create_new_project(data:CreateProject,db:Session=Depends(get_db),
                       current_user=Depends(get_current_user),owner=Depends(require_owner)):
    project=create_project(db,data,current_user)
    return project

@router.post("/updateproject/{project_id}")
def update_projects(project_id:int,data:UpdateProject,db:Session=Depends(get_db),
                       current_user=Depends(get_current_user),owner=Depends(require_owner)):
    project=update_projct(db,data,project_id)
    return {"result":"updated successfully"}
           

@router.delete("/deleteproject/{project_id}")
def delete_projects(project_id:int,db:Session=Depends(get_db),
                       current_user=Depends(get_current_user),owner=Depends(require_owner)):
    delete_project(db,project_id)
    return {
        "result":"project deleted successfully"
    }
