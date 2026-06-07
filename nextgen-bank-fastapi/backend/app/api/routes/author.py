from fastapi import APIRouter

router=APIRouter("/author")
@router.get("/")
def author():
    return {"author":"Bartek N. 1993"}