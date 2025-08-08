from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime
from app.core.settings import settings


router = APIRouter()


class HealthResponse(BaseModel):
    status: str
    app_name: str
    version: str
    timestamp: datetime


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        app_name=settings.app_name,
        version=settings.app_version,
        timestamp=datetime.now()
    )