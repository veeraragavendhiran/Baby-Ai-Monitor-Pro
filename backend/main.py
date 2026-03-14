from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Baby AI Monitor Pro - backend starting..."}
