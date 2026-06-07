from fastapi import APIRouter
from .routes import time_now,home,author

api_router=APIRouter()
api_router.include(home)
api_router.include(time_now)
apui_router.include(author)