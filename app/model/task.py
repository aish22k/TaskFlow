from sqlalchemy import (Column,String,DateTime,Integer,ForeignKey,Enum,)
from sqlalchemy.orm import relationship

from sqlalchemy.sql import func
from app.model.project import Project
from app.db.base import Base
from app.model.user import User
from app.schema.enumSchemas import TaskStatus
class Task(Base):
    __tablename__="task"

    task_id=Column(Integer, primary_key=True)
    title=Column(String, nullable=False)
    description=Column(String ,nullable=False)
    status=Column(Enum(TaskStatus),default=TaskStatus.TODO)
    project_id=Column(Integer,ForeignKey(Project.project_id))
    created_by=Column(Integer,ForeignKey(User.user_id))

    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now())

    project=relationship("Project",back_populates="tasks")