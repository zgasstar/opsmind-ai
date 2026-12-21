from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from typing import Annotated, TypeAlias
from core.database import SessionLocal

router = APIRouter(
    prefix='/testing_fastapi',
    tags=['testing_fastapi']
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency: TypeAlias = Annotated[Session, Depends(get_db)]

@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "OpsMind AI"
    }