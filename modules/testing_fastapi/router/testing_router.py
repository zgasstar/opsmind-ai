from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from typing import Annotated, TypeAlias
from core.database import SessionLocal
from core.dependencies import get_db

router = APIRouter(
    prefix='/testing_fastapi',
    tags=['testing_fastapi']
)

db_dependency: TypeAlias = Annotated[Session, Depends(get_db)]

@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "OpsMind AI"
    }