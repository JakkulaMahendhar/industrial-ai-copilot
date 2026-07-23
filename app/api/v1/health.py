from datetime import datetime
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "industrial-ai-copilot",
        "version": "1.0.0",
        "timestamp": datetime.utcnow(),
    }
