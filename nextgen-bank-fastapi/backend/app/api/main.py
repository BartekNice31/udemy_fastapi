from fastapi import APIRouter
from .routes import time_now,home,author,actual_path

api_router=APIRouter()
api_router.include_router(home.router) 
api_router.include_router(time_now.router)
api_router.include_router(author.router)
api_router.include_router(actual_path.router)