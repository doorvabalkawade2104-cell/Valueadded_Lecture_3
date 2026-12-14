from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def home():
    return {
        "message": "Welcome to my first API"
    }

@app.get("/POST")
def insert():
    return{
        "message":"record addedd successfully"
    }