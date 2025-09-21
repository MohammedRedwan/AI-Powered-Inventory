from fastapi import FastAPI
from database.routes import router
from pymongo import MongoClient

app = FastAPI()
app.include_router(router)
@app.get("/")

def read_root():
    return {"Hello": "World"}
  