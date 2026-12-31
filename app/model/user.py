from sqlalchemy import(Integer,String,Column,Boolean,DateTime,Enum)
from sqlalchemy.sql import func
from app.db.base import Base
from app.schema.enumSchemas import UserRole
class User(Base):
   __tablename__="users"

   user_id= Column( Integer, primary_key=True , index=True)
   name = Column( String,nullable=False)
   email=Column(String,unique=True, nullable=False)
   isActive=Column(Boolean, default=True)
   hashed_password = Column(String, nullable=False)
   role = Column(Enum(UserRole), default=UserRole.member)   
   created_at= Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
   updated_at=Column(
        DateTime(timezone=True),
        server_default=func.now()
    )