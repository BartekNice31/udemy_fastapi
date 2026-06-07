from fastapi import FastAPI 
from datetime import datetime

app = FastAPI(
    title="NextGen Bank - FastAPI"
    ,description="Fully features banking API built with FastAPI"
    ,version="0.0.1"
)

@app.get("/")
def route():
    return {"message":"Welcome to NextGen Bank API"}

@app.get("/time_now")
def time_now():
    return {"time":datetime.now()}