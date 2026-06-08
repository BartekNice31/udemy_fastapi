from fastapi import APIRouter
from datetime import datetime
from app.core.logging import get_logger

logger_time_now=get_logger()
router=APIRouter(prefix="/timenow")
@router.get("/")
def timenow():
    logger_time_now.info("Time now page accessed")
    logger_time_now.debug("Debug page accessed")
    logger_time_now.error("Error page accessed")            
    logger_time_now.warning("Warnig page accessed")
    logger_time_now.critical("Critical page accessed")
    return {"time now":datetime.now().strftime("%Y-%m-%d %H:%M:%S")}