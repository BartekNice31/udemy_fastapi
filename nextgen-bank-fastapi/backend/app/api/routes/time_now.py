from fastapi import APIRouter
from datetime import datetime

router=APIRouter()
@router.get("/timenow")
def timenow():
    return {"time now":datetime.now().strftime("%Y-%m-%d %H:%M:%S")}