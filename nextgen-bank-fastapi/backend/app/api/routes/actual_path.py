from fastapi import APIRouter
import os
router=APIRouter()
@router.get("/actualpath")
def actual_path():
    return {"message":f"{os.getcwd()}"}