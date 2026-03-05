from fastapi import FastAPI
from app.api import tasks
from app.db.base import engine
from app.db.models import Base

# In a professional setup, we'd use Alembic for migrations.
# For this prototype, we'll let SQLAlchemy create the tables on startup.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TODO-CLASS API", version="0.1.0")

app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Welcome to the TODO-CLASS API"}
