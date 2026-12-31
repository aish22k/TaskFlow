from sqlalchemy import (Column, String, Integer, DateTime,ForeignKey)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.model.user import User
from app.db.base import Base

class Project(Base):
    __tablename__="project"

    project_id=Column(Integer, primary_key=True)
    project_name=Column(String, nullable=False)
    p_description=Column(String, nullable=False)
    owner_id=Column(Integer, ForeignKey(User.user_id))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    tasks = relationship("Task", back_populates="project")