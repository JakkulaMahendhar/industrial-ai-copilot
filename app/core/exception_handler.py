from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import IndustrialAIException


async def industrial_exception_handler(request: Request, exc: IndustrialAIException):

    return JSONResponse(status_code=exc.status_code, content={"error": exc.message})
