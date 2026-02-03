from sqlalchemy.orm import Session
from .models import Task
from .schemas import TaskCreate, TaskUpdate


# Create Task
def create_task(db: Session, task: TaskCreate):
    db_task = Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


# Get All Tasks
def get_tasks(db: Session):
    return db.query(Task).all()


# Get Task by ID
def get_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()


# Update Task
def update_task(db: Session, task_id: int, task_data: TaskUpdate):
    task = get_task(db, task_id)
    if not task:
        return None

    update_data = task_data.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


# Delete Task
def delete_task(db: Session, task_id: int):
    task = get_task(db, task_id)
    if not task:
        return False

    db.delete(task)
    db.commit()
    return True


# Filter Tasks by Status
def get_tasks_by_status(db: Session, completed: bool):
    return db.query(Task).filter(Task.is_completed == completed).all()
