from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def firstApi():
    return {"message": "hola mundo"}