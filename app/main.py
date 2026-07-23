from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import log
from app.api.v1.health import router
from app.core.exception_handler import industrial_exception_handler

from app.core.exceptions import IndustrialAIException

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

app.add_exception_handler(IndustrialAIException, industrial_exception_handler)

app.include_router(router, prefix="/api/v1")


@app.on_event("startup")
async def startup():

    log.info("IndustrialAI Copilot started")


@app.get("/")
def root():

    return {"application": settings.APP_NAME, "version": settings.VERSION}
