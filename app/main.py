from fastapi import FastAPI
from app.api.v1 import auth,users,project,task
from app.db.base import Base
from app.db.session import engine
from app.core.logging import logger
Base.metadata.create_all(bind=engine)

app=FastAPI()

logger.info("Application started")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(project.router)
app.include_router(task.router)
@app.get("/")
def hello():
    return "hello from task Maneger"