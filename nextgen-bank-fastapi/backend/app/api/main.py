from fastapi import APIRouter
from .routes import time_now,home

api_router=APIRouter()
api_router.include(home)
api_router.include(time_now)