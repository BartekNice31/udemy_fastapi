from fastapi import APIRouter
from datetime import datetime

router=APIRouter("/timenow")
@router.get("/")
def timenow():
    return {"time now":datetime.now().strftime("%Y-%m-%d %H:%M:%S")}