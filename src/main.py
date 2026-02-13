from fastapi import FastAPI, Depends, HTTPException
from database import init_db, get_session
from sqlmodel import select
from models import Project, Task, ProjectUpdate, TaskUpdate, User, UserCreate, UserRead
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from contextlib import asynccontextmanager
from scalar_fastapi import get_scalar_api_reference
from auth import hash_password, verify_password
from fastapi.security import OAuth2PasswordRequestForm
from auth import verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES,get_current_user
from datetime import timedelta
from models import Token # Add Token to imports

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
app = FastAPI(lifespan=lifespan)
@app.get("/scalar",include_in_schema=False)
async def scalar_api_reference():
    return get_scalar_api_reference(
        title="DevTrack API",
        openapi_url=app.openapi_url,
    )
@app.post("/token", response_model=Token)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session)
):
    # 1. Find the user by username (or email)
    # Note: OAuth2 forms always send "username", even if it's an email field.
    result = await session.execute(select(User).where(User.username == form_data.username))
    user = result.scalar_one_or_none()
    
    # 2. Check if user exists AND password is correct
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password 🚫",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 3. Create the Token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, # "sub" = subject (who does this token belong to?)
        expires_delta=access_token_expires
    )
    
    # 4. Return the Token
    return Token(access_token=access_token, token_type="bearer")
@app.post("/register", response_model=UserRead)
async def register_user(user_create: UserCreate, session: AsyncSession = Depends(get_session)):
    user = User(
        username=user_create.username,
        email=user_create.email,
        password_hash=hash_password(user_create.password)
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user

@app.post("/projects", response_model=Project)
async def create_project(project: Project, session: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    project.owner_id = current_user.id
    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project
@app.get("/projects", response_model=List[Project])
async def read_projects(session: AsyncSession = Depends(get_session), current_user: User = Depends(get_current_user)):
    result = await session.execute(select(Project).where(Project.owner_id == current_user.id))
    return result.scalars().all()
@app.patch("/projects/{project_id}", response_model=Project)
async def update_project(project_id: int, project_update: ProjectUpdate, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in project_update.model_dump(exclude_unset=True).items():
        setattr(project, key, value)
    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project
@app.delete("/projects/{project_id}")
async def delete_project(project_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    session.delete(project)
    await session.commit()
    return {"detail": "Project deleted"}

@app.post("/tasks", response_model=Task)
async def create_task(task: Task, session: AsyncSession = Depends(get_session)):
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
@app.get("/tasks", response_model=List[Task])
async def read_tasks(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task))
    return result.scalars().all()
@app.patch("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task_update: TaskUpdate, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    for key, value in task_update.model_dump(exclude_unset=True).items():
        setattr(task, key, value)
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    session.delete(task)
    await session.commit()
    return {"detail": "Task deleted"}