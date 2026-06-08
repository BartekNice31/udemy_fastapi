from fastapi import APIRouter
from app.core.logging import get_logger
router=APIRouter(prefix="/home")
logger=get_logger()

@router.get("/")
def home():
    logger.info("Home page accessed")
    logger.debug("Debug page accessed")
    logger.error("Error page accessed")
    logger.warning("Warnig page accessed")
    logger.critical("Critical page accessed")
    return {"message":"Welcome to NextGen Bank API"}