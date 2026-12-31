from enum import Enum

class UserRole(str,Enum):
    maneger="maneger"
    teamLead="teamlead"
    member="member"

class TaskStatus(str,Enum):
    TODO='TODO'
    IN_PROGRESS='IN_PROGRESS'
    DONE='DONE'