from fastapi import FastAPI
from pydantic import BaseModel
from dict import courses

app = FastAPI()

@app.get("/hi")
def welcome():
    return {"message": "Welcome to FastAPI"}

@app.get("/example")
def diction(courseid: int):
    if courseid in courses:
        return courses[courseid]
    return {"message": "Course not found"}
