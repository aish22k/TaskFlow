from pydantic import BaseModel,EmailStr
from app.schema.enumSchemas import UserRole,TaskStatus
from datetime import datetime
from typing import Optional
#schemas for User 
class CreateUser(BaseModel):
    name:str
    email:EmailStr
    password:str
    

class UpdateUser(BaseModel):
    email:Optional[EmailStr]=None
    name:Optional[str]=None
    password:Optional[str]=None
    


class LoginUser(BaseModel):
    email:EmailStr
    Password:str

class UserResponse(BaseModel):
    user_id:int
    name:str
    email:EmailStr
    role:str
    isActive:bool
    created_at:datetime
    updated_at:datetime

    class Config:
        from_attributes=True

        
#Schemas for the project

class CreateProject(BaseModel):
    project_name:str
    p_description:str
   
    
class ProjectResponce(BaseModel):
    project_id:int 
    project_name:str
    p_description:str
    owner_id: int
    created_at:datetime
   
    class Config:
        from_attributes=True

class UpdateProject(BaseModel):
    project_name:Optional[str]=None
    p_description:Optional[str]=None


#schema for Task

class CreateTask(BaseModel):
    title:str
    t_desc:str
    status:TaskStatus

class ResponceTask(BaseModel):
    task_id:int
    title:str
    t_desc:str
    status:TaskStatus
    project_id:int
    created_by:str
    class Config:
        from_attributes=True

class UpdateTask(BaseModel):
    title:Optional[str]=None
    status:Optional[TaskStatus]=None
    t_desc:Optional[str]=None


#Schemas for  proMember

class CreatProMember(BaseModel):
    user_id:int
    project_id:int


class UpdateProMember(BaseModel):
    user_id:int
    project_id:int

class ResponceProMember(BaseModel):
    id:int
    user_id:int
    project_id:int
    role:UserRole
    is_active:str

    class Config:
        from_attributes=True