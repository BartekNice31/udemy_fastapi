from fastapi import APIRouter
from app.core.logging import get_logger

logger_author=get_logger()

router=APIRouter()
@router.get("/author")
def author():
    logger_author.info("Author page accessed")
    logger_author.debug("Debug page accessed")
    logger_author.error("Error page accessed")
    logger_author.warning("Warnig page accessed")
    logger_author.critical("Critical page accessed")
    return {"author":"Bartek N. 1993"}