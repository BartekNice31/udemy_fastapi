from fastapi import APIRouter
from app.core.logging import get_logger

logger_actual_path=get_logger()

import os
router=APIRouter(prefix="/actualpath")
@router.get("/")
def actual_path():
    logger_actual_path.info("Actual path page accessed")
    logger_actual_path.debug("Debug page accessed")
    logger_actual_path.error("Error page accessed")
    logger_actual_path.warning("Warnig page accessed")
    logger_actual_path.critical("Critical page accessed")
    return {"message":f"{os.getcwd()}"}