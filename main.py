from fastapi import FastAPI
from ulid import ULID

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello World"}
