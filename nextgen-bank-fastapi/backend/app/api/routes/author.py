from fastapi import APIRouter

router=APIRouter()
@router.get("/author")
def author():
    return {"author":"Bartek N. 1993"}