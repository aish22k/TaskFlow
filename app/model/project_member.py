from sqlalchemy import Column,Integer ,ForeignKey,Boolean,Enum

from app.model.user import User
from app.model.project import Project 
from app.db.base import Base
from app.schema.enumSchemas import UserRole
class ProMember(Base):
    __tablename__= "project_member"

    proMember_id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey(User.user_id))
    project_id=Column(Integer,ForeignKey(Project.project_id))
    role=Column(Enum(UserRole),default=UserRole.member)
    is_active= Column(Boolean, default=True)


