from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from backend.db.database import get_db
from backend.db.models import Task, User
from backend.schemas.task import TaskCreate, TaskResponse, TaskStatusUpdate
from backend.agents.graph import agent_executor

router = APIRouter()

# Mock get_current_user for now
def get_current_user(db: Session = Depends(get_db)):
    user = db.query(User).first()
    if not user:
        user = User(email="admin@example.com", hashed_password="hashed")
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

def run_agent_task(task_id: int, user_request: str, db: Session):
    try:
        initial_state = {
            "task_id": task_id,
            "user_request": user_request,
            "current_agent": "system",
            "status": "PENDING"
        }
        
        # In a real system, we'd iterate over agent_executor.stream and update DB incrementally
        # For simplicity, we just invoke it entirely.
        final_state = agent_executor.invoke(initial_state)
        
        # Update Task in DB
        db_task = db.query(Task).filter(Task.id == task_id).first()
        if db_task:
            db_task.status = final_state.get("status", "COMPLETED")
            db_task.result = {"report": final_state.get("final_report", final_state.get("draft_report"))}
            db.commit()
            
    except Exception as e:
        db_task = db.query(Task).filter(Task.id == task_id).first()
        if db_task:
            db_task.status = "FAILED"
            db_task.logs = {"error": str(e)}
            db.commit()

@router.post("/", response_model=TaskResponse)
def create_task(task_in: TaskCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_task = Task(title=task_in.title, description=task_in.description, owner_id=current_user.id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    background_tasks.add_task(run_agent_task, db_task.id, task_in.description, Session(bind=db.get_bind()))
    
    return db_task

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@router.get("/{task_id}/result")
def get_task_result(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    if db_task.status not in ["COMPLETED", "FAILED", "REJECTED"]:
        raise HTTPException(status_code=400, detail="Task not finished")
    return db_task.result
