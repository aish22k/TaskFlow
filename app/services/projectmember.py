from sqlalchemy.orm import Session
from app.schema.schemas import CreatProMember,UpdateProMember
from app.model.project_member import ProMember

#def get_pro

def create_project_member(db:Session, pro_mem_in:CreatProMember):
    newProMember=ProMember(
        user_id = pro_mem_in.user_id,
        project_id=pro_mem_in.project_id,    
    )
    db.add(newProMember)
    db.commit()
    db.refresh()
    return newProMember


def update_project_member(db:Session,db_data:ProMember,data_in:UpdateProMember):
    pass

