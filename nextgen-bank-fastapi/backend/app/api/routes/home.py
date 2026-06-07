from fastapi import APIRouter

router=APIRouter("/home")
@router.get("/")
def home():
    return {"message":"Welcome to NextGen Bank API"}