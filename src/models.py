from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=False)
    email: str = Field(index=True, unique=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
class UserCreate(SQLModel, table=False):
    username: str
    email: str
    password: str = Field(min_length=6)
class UserRead(SQLModel, table=False):
    id: int
    username: str
    email: str
    created_at: datetime      
class UsersInDB(User):
    password_hash: str       
class Token(SQLModel, table=False): 
    access_token: str
    token_type: str = "bearer"     
class Project(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    owner_id: Optional[int] = Field(default=None, foreign_key="user.id")
    name: str
    description: Optional[str] = None
    tasks : list["Task"] = Relationship(back_populates="project")
class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    status: str = "Pending"  # Pending, In Progress, Done
    priority: str = "Medium" # Low, Medium, High
    project_id : Optional[int] = Field(default=None,foreign_key="project.id")
    project : Optional[Project] = Relationship(back_populates="tasks") 
class ProjectUpdate(SQLModel, table=False):
    name: Optional[str] = None
    description: Optional[str] = None  
    project_id: Optional[int] = None
class TaskUpdate(SQLModel, table=False):
    title: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None      
    project_id: Optional[int] = None
